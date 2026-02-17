#!/usr/bin/env python3
import boto3
import json
import sys

def configure_template(table_name, document_type, fields, validation_rules=None):
    """Configura template customizado no DynamoDB"""
    
    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table(table_name)
    
    item = {
        'document_type': document_type,
        'fields': fields,
        'validation': validation_rules or {}
    }
    
    table.put_item(Item=item)
    print(f"✅ Template '{document_type}' configurado com sucesso!")
    print(json.dumps(item, indent=2))

if __name__ == '__main__':
    # Exemplo de uso
    configure_template(
        table_name='doc-extractor-templates',
        document_type='custom_invoice',
        fields=['invoice_number', 'total', 'date', 'vendor'],
        validation_rules={'total': 'numeric', 'date': 'date'}
    )
