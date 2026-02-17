#!/usr/bin/env python3
"""
Script para processar múltiplos documentos em lote
"""
import requests
import base64
import json
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

def process_document(api_url, pdf_path, doc_type):
    """Processa um documento"""
    try:
        with open(pdf_path, 'rb') as f:
            pdf_bytes = f.read()
        
        pdf_base64 = base64.b64encode(pdf_bytes).decode('utf-8')
        
        response = requests.post(
            f"{api_url}/extract?type={doc_type}",
            headers={'Content-Type': 'application/pdf'},
            data=pdf_base64,
            timeout=60
        )
        
        if response.status_code == 200:
            return {
                'file': pdf_path.name,
                'success': True,
                'data': response.json()
            }
        else:
            return {
                'file': pdf_path.name,
                'success': False,
                'error': response.text
            }
    except Exception as e:
        return {
            'file': pdf_path.name,
            'success': False,
            'error': str(e)
        }

def batch_process(api_url, folder_path, doc_type, max_workers=5):
    """Processa todos os PDFs de uma pasta"""
    pdf_files = list(Path(folder_path).glob('*.pdf'))
    
    print(f"📁 Encontrados {len(pdf_files)} arquivos PDF")
    print(f"🚀 Processando com {max_workers} workers...\n")
    
    results = []
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(process_document, api_url, pdf, doc_type): pdf 
            for pdf in pdf_files
        }
        
        for future in as_completed(futures):
            result = future.result()
            results.append(result)
            
            if result['success']:
                print(f"✅ {result['file']}")
            else:
                print(f"❌ {result['file']}: {result['error']}")
    
    # Salva resultados
    output_file = 'batch_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n📊 Resultados salvos em: {output_file}")
    print(f"✅ Sucesso: {sum(1 for r in results if r['success'])}/{len(results)}")

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 4:
        print("Uso: python batch_process.py <API_URL> <FOLDER> <DOC_TYPE>")
        sys.exit(1)
    
    api_url = sys.argv[1]
    folder = sys.argv[2]
    doc_type = sys.argv[3]
    
    batch_process(api_url, folder, doc_type)
