#!/usr/bin/env python3
"""
Script para popular DynamoDB com templates padrão
Execute após o deploy para garantir que todos os templates estão disponíveis
"""
import boto3
import sys

def setup_templates(table_name='doc-extractor-templates'):
    """Popula DynamoDB com templates padrão"""
    
    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table(table_name)
    
    templates = {
        'boleto': {
            'description': 'Boleto bancário brasileiro',
            'fields': [
                'codigo_barras',
                'linha_digitavel',
                'valor',
                'vencimento',
                'beneficiario',
                'cnpj_beneficiario',
                'pagador',
                'cpf_cnpj_pagador',
                'nosso_numero',
                'numero_documento',
                'data_documento',
                'data_processamento'
            ],
            'validation': {
                'valor': 'numeric',
                'vencimento': 'date',
                'data_documento': 'date',
                'cnpj_beneficiario': 'cnpj'
            }
        },
        'fatura': {
            'description': 'Fatura comercial',
            'fields': [
                'numero_fatura',
                'cnpj_emissor',
                'razao_social_emissor',
                'cnpj_destinatario',
                'razao_social_destinatario',
                'valor_total',
                'data_emissao',
                'data_vencimento',
                'forma_pagamento',
                'dados_bancarios',
                'itens'
            ],
            'validation': {
                'valor_total': 'numeric',
                'cnpj_emissor': 'cnpj',
                'data_emissao': 'date',
                'data_vencimento': 'date'
            }
        },
        'identidade': {
            'description': 'Documento de identidade (RG, CNH, Passaporte)',
            'fields': [
                'tipo_documento',
                'numero',
                'nome_completo',
                'data_nascimento',
                'cpf',
                'rg',
                'orgao_emissor',
                'uf_emissor',
                'data_emissao',
                'data_validade',
                'filiacao',
                'naturalidade'
            ],
            'validation': {
                'cpf': 'cpf',
                'data_nascimento': 'date',
                'data_emissao': 'date'
            }
        },
        'certidao_imovel': {
            'description': 'Certidão de matrícula de imóvel',
            'fields': [
                'matricula',
                'cartorio',
                'comarca',
                'proprietario',
                'cpf_cnpj_proprietario',
                'endereco_imovel',
                'area_total',
                'area_construida',
                'valor_venal',
                'onus_gravames',
                'data_registro'
            ],
            'validation': {
                'area_total': 'numeric',
                'area_construida': 'numeric',
                'valor_venal': 'numeric',
                'data_registro': 'date'
            }
        },
        'contrato': {
            'description': 'Contrato comercial ou civil',
            'fields': [
                'numero_contrato',
                'tipo_contrato',
                'partes_contratantes',
                'objeto',
                'valor',
                'vigencia_inicio',
                'vigencia_fim',
                'forma_pagamento',
                'clausulas_principais',
                'multa_rescisao',
                'foro'
            ],
            'validation': {
                'valor': 'numeric',
                'vigencia_inicio': 'date',
                'vigencia_fim': 'date'
            }
        },
        'nota_fiscal': {
            'description': 'Nota fiscal eletrônica (NF-e)',
            'fields': [
                'numero_nf',
                'serie',
                'modelo',
                'cnpj_emissor',
                'razao_social_emissor',
                'cnpj_destinatario',
                'razao_social_destinatario',
                'valor_total',
                'valor_icms',
                'valor_ipi',
                'data_emissao',
                'chave_acesso',
                'protocolo_autorizacao',
                'itens'
            ],
            'validation': {
                'valor_total': 'numeric',
                'cnpj_emissor': 'cnpj',
                'cnpj_destinatario': 'cnpj',
                'data_emissao': 'date'
            }
        },
        'guia_imposto': {
            'description': 'Guia de recolhimento de impostos (DARF, GPS, GARE)',
            'fields': [
                'tipo_guia',
                'codigo_receita',
                'numero_referencia',
                'codigo_barras',
                'valor_principal',
                'valor_multa',
                'valor_juros',
                'valor_total',
                'vencimento',
                'contribuinte',
                'cpf_cnpj_contribuinte',
                'periodo_apuracao',
                'data_pagamento'
            ],
            'validation': {
                'valor_total': 'numeric',
                'vencimento': 'date',
                'cpf_cnpj_contribuinte': 'cnpj_or_cpf'
            }
        }
    }
    
    print(f"📦 Populando tabela {table_name} com {len(templates)} templates...")
    
    for doc_type, config in templates.items():
        try:
            table.put_item(Item={
                'document_type': doc_type,
                **config
            })
            print(f"  ✅ {doc_type}")
        except Exception as e:
            print(f"  ❌ {doc_type}: {str(e)}")
    
    print("\n✅ Templates configurados com sucesso!")
    print("\nTemplates disponíveis:")
    for doc_type, config in templates.items():
        print(f"  - {doc_type}: {config['description']}")

if __name__ == '__main__':
    table_name = sys.argv[1] if len(sys.argv) > 1 else 'doc-extractor-templates'
    setup_templates(table_name)
