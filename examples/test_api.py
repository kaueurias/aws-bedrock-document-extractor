#!/usr/bin/env python3
import requests
import sys
import base64

def test_extraction(api_url, pdf_path, doc_type='boleto'):
    """Testa a API de extração"""
    
    print(f"📄 Testando extração de {doc_type}...")
    print(f"   Arquivo: {pdf_path}")
    print(f"   API: {api_url}")
    
    with open(pdf_path, 'rb') as f:
        pdf_bytes = f.read()
    
    pdf_base64 = base64.b64encode(pdf_bytes).decode('utf-8')
    
    response = requests.post(
        f"{api_url}/extract?type={doc_type}",
        headers={'Content-Type': 'application/pdf'},
        data=pdf_base64
    )
    
    if response.status_code == 200:
        result = response.json()
        print("\n✅ Sucesso!")
        print(f"\nDados extraídos:")
        import json
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"\n❌ Erro: {response.status_code}")
        print(response.text)

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Uso: python test_api.py <API_URL> <PDF_PATH> [DOC_TYPE]")
        sys.exit(1)
    
    api_url = sys.argv[1]
    pdf_path = sys.argv[2]
    doc_type = sys.argv[3] if len(sys.argv) > 3 else 'boleto'
    
    test_extraction(api_url, pdf_path, doc_type)
