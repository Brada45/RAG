import os
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from collections import Counter
from docx import Document
from docx.shared import Inches

# =========================================================
# KONFIGURACIJA
# =========================================================

INPUT_FOLDERS = [
    "rezultati_base",
    "rezultati_bge-m3",
    "rezultati_small"
]

OUTPUT_FOLDER = "analiza_output"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# =========================================================
# GLAVNA KLASA
# =========================================================

class RAGAnalyzer:

    def __init__(self, folders):

        self.folders = folders
        self.df = pd.DataFrame()

    # =====================================================
    # REGEX POMOCNE
    # =====================================================

    def extract_value(self, pattern, text, default="N/A"):

        match = re.search(pattern, text, re.MULTILINE)

        return match.group(1).strip() if match else default

    def extract_question_block(self, text, question_number):

        pattern = rf"PITANJE {question_number}(.*?)(?=PITANJE {question_number + 1}|ZAVRSNA STATISTIKA)"

        match = re.search(pattern, text, re.DOTALL)

        return match.group(1) if match else ""

    def extract_best_score(self, question_block):

        match = re.search(r"Score:\s*([0-9.]+)", question_block)

        return float(match.group(1)) if match else 0.0

    def extract_answer(self, question_block):

        match = re.search(
            r"=== GEMMA ANSWER ===\s*(.*?)\s*Vrijeme za pitanje:",
            question_block,
            re.DOTALL
        )

        if not match:
            return "Bez odgovora"

        answer = match.group(1).strip()

        if "I could not find the answer" in answer:
            return "Bez odgovora"

        return answer.replace("\n", " ")

    def extract_question_time(self, question_block):

        match = re.search(
            r"Vrijeme za pitanje:\s*([0-9.]+)",
            question_block
        )

        return float(match.group(1)) if match else 0.0

    # =====================================================
    # ACCURACY HEURISTIKA
    # =====================================================

    def calculate_accuracy(self, answer, score):

        if answer == "Bez odgovora":
            return 0.0

        if score >= 0.8:
            return 1.0

        if score >= 0.5:
            return 0.5

        return 0.2

    # =====================================================
    # PARSIRANJE
    # =====================================================

    def parse_all_files(self):

        rows = []

        for folder in self.folders:

            model_name = folder.replace("rezultati_", "")

            txt_files = [
                f for f in os.listdir(folder)
                if f.endswith(".txt")
            ]

            for filename in txt_files:

                filepath = os.path.join(folder, filename)

                with open(filepath, "r", encoding="utf-8") as f:
                    text = f.read()

                chunk_size = int(
                    self.extract_value(
                        r"Chunk size:\s*(\d+)",
                        text,
                        "0"
                    )
                )

                overlap = self.extract_value(
                    r"Overlap percentage:\s*(\d+%)",
                    text,
                    "0%"
                )

                total_chunks = int(
                    self.extract_value(
                        r"Ukupno chunkova:\s*(\d+)",
                        text,
                        "0"
                    )
                )

                embedding_time = float(
                    self.extract_value(
                        r"Vrijeme embeddinga:\s*([0-9.]+)",
                        text,
                        "0"
                    )
                )

                # =========================================
                # PITANJA
                # =========================================

                for q_num in [1, 2, 3]:

                    q_block = self.extract_question_block(
                        text,
                        q_num
                    )

                    answer = self.extract_answer(q_block)

                    score = self.extract_best_score(q_block)

                    q_time = self.extract_question_time(q_block)

                    accuracy = self.calculate_accuracy(
                        answer,
                        score
                    )

                    rows.append({

                        "model": model_name,
                        "filename": filename,

                        "chunk_size": chunk_size,
                        "overlap": overlap,
                        "total_chunks": total_chunks,

                        "embedding_time": embedding_time,

                        "question": f"Q{q_num}",

                        "answer": answer,
                        "score": score,
                        "q_time": q_time,
                        "accuracy": accuracy
                    })

        self.df = pd.DataFrame(rows)

    # =====================================================
    # OSNOVNA STATISTIKA
    # =====================================================

    def generate_statistics(self):

        stats = self.df.groupby(
            ["model", "chunk_size", "overlap"]
        ).agg({

            "score": ["mean", "std", "max"],
            "q_time": ["mean"],
            "embedding_time": ["mean"],
            "accuracy": ["mean"]

        }).reset_index()

        stats.columns = [

            "_".join(col).strip("_")
            for col in stats.columns.values
        ]

        stats = stats.sort_values(
            by="score_mean",
            ascending=False
        )

        stats.to_csv(
            os.path.join(
                OUTPUT_FOLDER,
                "statistika.csv"
            ),
            index=False
        )

        print("\n================================================")
        print("TOP 10 KONFIGURACIJA")
        print("================================================\n")

        print(
            stats.head(10)[[
                "model",
                "chunk_size",
                "overlap",
                "score_mean",
                "q_time_mean"
            ]]
        )

        self.stats = stats

    # =====================================================
    # FAILURE RATE
    # =====================================================

    def analyze_failures(self):

        failures = (
            self.df["answer"] == "Bez odgovora"
        ).sum()

        total = len(self.df)

        failure_rate = failures / total * 100

        print("\n================================================")
        print("FAILURE RATE")
        print("================================================\n")

        print(f"Ukupno odgovora: {total}")
        print(f"Bez odgovora: {failures}")
        print(f"Failure rate: {failure_rate:.2f}%")

    def analyze_failure_patterns(self):

        failures = self.df[self.df["answer"] == "Bez odgovora"]

        print("\n================================================")
        print("ANALIZA NEUSPJESNIH ODGOVORA")
        print("================================================\n")

        if failures.empty:
            print("Nema neuspjesnih odgovora.")
            return

        for column in ["model", "question", "chunk_size"]:
            print(f"Po {column}:")
            print(failures.groupby(column).size(), "\n")

    # =====================================================
    # STABILNOST MODELA
    # =====================================================

    def analyze_stability(self):

        stability = self.df.groupby(
            ["model", "chunk_size", "overlap"]
        )["score"].std().reset_index()

        stability.columns = [
            "model",
            "chunk_size",
            "overlap",
            "score_std"
        ]

        stability = stability.sort_values(
            by="score_std"
        )

        print("\n================================================")
        print("NAJSTABILNIJE KONFIGURACIJE")
        print("================================================\n")

        print(stability.head(10))

    # =====================================================
    # ODGOVORI
    # =====================================================

    def analyze_answer_consistency(self):

        print("\n================================================")
        print("KONZISTENTNOST ODGOVORA")
        print("================================================\n")

        grouped = self.df.groupby(
            ["model", "question"]
        )

        for name, group in grouped:

            answers = group["answer"].tolist()

            counter = Counter(answers)

            most_common = counter.most_common()
            print(f"\n{name}")

            for ans, count in most_common:

                print(f"{count}x -> {ans[:100]}")

    # =====================================================
    # GRAFICI
    # =====================================================

    def plot_score_by_model(self):

        avg_scores = self.df.groupby(
            "model"
        )["score"].mean()

        plt.figure(figsize=(8, 5))

        avg_scores.plot(kind="bar")

        plt.title("Prosjecan Score po Modelu")
        plt.ylabel("Score")

        plt.tight_layout()

        plt.savefig(
            os.path.join(
                OUTPUT_FOLDER,
                "score_po_modelu.png"
            )
        )

        plt.close()

    # =====================================================

    def plot_chunk_analysis(self):

        grouped = self.df.groupby(
            "chunk_size"
        )["score"].mean()

        plt.figure(figsize=(8, 5))

        grouped.plot(kind="line", marker="o")

        plt.title("Chunk Size vs Score")
        plt.ylabel("Score")

        plt.tight_layout()

        plt.savefig(
            os.path.join(
                OUTPUT_FOLDER,
                "chunk_vs_score.png"
            )
        )

        plt.close()


    
    # =====================================================
    # SCORE GRAFICI PO MODELU
    # =====================================================

    def plot_score_distribution_per_model(self):

        models = self.df["model"].unique()

        for model in models:

            model_df = self.df[
                self.df["model"] == model
            ]

            grouped = model_df.groupby(
                "chunk_size"
            )["score"]

            stats = grouped.agg([
                "mean",
                "std"
            ]).reset_index()

            stats = stats.sort_values(
                by="chunk_size"
            )

            x_labels = stats["chunk_size"].astype(str)

            means = stats["mean"]
            stds = stats["std"]

            plt.figure(figsize=(12, 7))

            bars = plt.bar(
                x_labels,
                means,
                yerr=stds,
                capsize=6
            )

            plt.title(
                f"Average Score with Standard Deviation ({model})",
                fontsize=14
            )

            plt.xlabel("Chunk Size")
            plt.ylabel("Average Score")

            plt.grid(
                axis="y",
                linestyle="--",
                alpha=0.4
            )

            plt.ylim(
                0,
                max(means + stds) + 0.1
            )

            # mean vrijednosti
            for i, (mean, std) in enumerate(
                zip(means, stds)
            ):

                plt.text(
                    i,
                    mean + 0.01,
                    f"{mean:.3f}",
                    ha='center',
                    fontsize=10
                )

                plt.text(
                    i,
                    mean + std + 0.02,
                    f"σ: {std:.3f}",
                    ha='center',
                    fontsize=9
                )

            plt.tight_layout()

            plt.savefig(
                os.path.join(
                    OUTPUT_FOLDER,
                    f"score_distribution_{model}.png"
                )
            )

            plt.close()


    def plot_failure_rate(self):

        # failure rate po modelu
        grouped = self.df.groupby("model")["answer"]

        failure_rate = grouped.apply(
            lambda x: (x == "Bez odgovora").mean() * 100
        ).sort_values()

        plt.figure(figsize=(8, 5))

        failure_rate.plot(kind="bar")

        plt.title("Failure Rate po Modelu (%)")
        plt.ylabel("Failure Rate (%)")
        plt.xlabel("Model")

        plt.tight_layout()

        output_path = os.path.join(
            OUTPUT_FOLDER,
            "failure_rate_po_modelu.png"
        )

        plt.savefig(output_path)
        plt.close()

    def plot_avg_score_per_question(self):

        models = self.df["model"].unique()

        for model in models:

            model_df = self.df[self.df["model"] == model]

            grouped = model_df.groupby(
                ["chunk_size", "question"]
            )["score"].mean().unstack()

            plt.figure(figsize=(10, 6))

            grouped.plot(kind="bar")

            plt.title(f"Prosječan score po pitanju i chunk_size ({model})")
            plt.ylabel("Score")
            plt.xlabel("Chunk Size")

            plt.ylim(0, 1)

            plt.grid(axis="y", linestyle="--", alpha=0.4)

            plt.tight_layout()

            plt.savefig(
                os.path.join(
                    OUTPUT_FOLDER,
                    f"avg_score_question_chunk_{model}.png"
                )
            )

            plt.close()

    def plot_answer_distribution(self):
        grouped = self.df.groupby(
            ["model", "question", "answer"]
        ).size().reset_index(name="count")

        # pivot za stacked bar
        pivot = grouped.pivot_table(
            index=["model", "question"],
            columns="answer",
            values="count",
            fill_value=0
        )

        # sortiranje radi čitljivosti
        pivot = pivot.sort_index()

        ax = pivot.plot(
            kind="barh",
            stacked=True,
            figsize=(14, 10),
            colormap="tab20"
        )

        plt.title("Distribucija odgovora po modelu i pitanju")
        plt.xlabel("Broj odgovora")
        plt.ylabel("Model + Pitanje")

        plt.legend(
            title="Odgovori",
            bbox_to_anchor=(1.05, 1),
            loc="upper left"
        )

        plt.tight_layout()

        plt.savefig(
            os.path.join(
                OUTPUT_FOLDER,
                "answer_distribution_model_question.png"
            )
        )

        plt.close()

    def analyze_and_plot_accuracy_by_question_and_chunk(self):

        # =====================================================
        # 1. AGREGACIJA
        # =====================================================

        grouped = self.df.groupby(
            ["model", "question", "chunk_size"]
        )["accuracy"].mean().reset_index()

        # pretvaranje u %
        grouped["accuracy_percent"] = grouped["accuracy"] * 100

        # =====================================================
        # 2. ISPIS U KONZOLU
        # =====================================================

        print("\n================================================")
        print("ACCURACY (%) PO MODELU / PITANJU / CHUNK SIZE")
        print("================================================\n")

        print(
            grouped.sort_values(
                ["model", "question", "chunk_size"]
            )
        )

        # =====================================================
        # 3. GRAF (po modelu)
        # =====================================================

        models = grouped["model"].unique()

        for model in models:

            model_df = grouped[grouped["model"] == model]

            pivot = model_df.pivot(
                index="chunk_size",
                columns="question",
                values="accuracy_percent"
            )

            plt.figure(figsize=(10, 6))

            pivot.plot(kind="bar")

            plt.title(f"Accuracy po chunk_size i pitanju ({model})")
            plt.ylabel("Accuracy (%)")
            plt.xlabel("Chunk size")

            plt.ylim(0, 100)

            plt.grid(axis="y", linestyle="--", alpha=0.4)

            plt.legend(title="Question")

            plt.tight_layout()

            output_path = os.path.join(
                OUTPUT_FOLDER,
                f"accuracy_chunk_question_{model}.png"
            )

            plt.savefig(output_path)

            plt.close()

            print(f"Graf sačuvan: {output_path}")

    
    # =====================================================
    # POKRETANJE SVEGA
    # =====================================================

    def run(self):

        print("\nParsiranje fajlova...")
        self.parse_all_files()

        print("Generisanje statistike...")
        self.generate_statistics()

        print("Analiza failure rate...")
        self.analyze_failures()

        self.analyze_failure_patterns()

        print("Analiza stabilnosti...")
        self.analyze_stability()

        print("Analiza konzistentnosti...")
        self.analyze_answer_consistency()

        print("Generisanje grafika...")

        self.plot_score_by_model()

        self.plot_chunk_analysis()

        self.plot_score_distribution_per_model()

        self.plot_failure_rate()

        self.plot_avg_score_per_question()

        self.plot_answer_distribution()

        self.analyze_and_plot_accuracy_by_question_and_chunk()

        print("\n================================================")
        print("GOTOVO")
        print("================================================")
        print(f"Rezultati sacuvani u: {OUTPUT_FOLDER}")


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    analyzer = RAGAnalyzer(INPUT_FOLDERS)

    analyzer.run()