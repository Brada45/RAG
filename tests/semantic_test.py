import requests

def test_kubernetes_query():
    response = requests.get("http://127.0.0.1:8000/ask?question=Which MCU pins are used for USART3_TX and USART3_RX?")
    
    if response.status_code != 200:
        raise Exception(f"Server returned {response.status_code}: {response.text}")
    
    answer = response.json()["answer"]

    # Check for key concepts
    print("Answer received:", answer)
    assert "PB11" in answer, "Missing 'USART3_RX' keyword"
    assert "PB10" in answer, "Missing 'USART3_TX' keyword"

    print("✅ USART3 query test passed")

if __name__ == "__main__":
    test_kubernetes_query()
    print("All semantic tests passed!")