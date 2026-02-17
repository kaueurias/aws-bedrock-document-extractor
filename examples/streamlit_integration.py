"""
Exemplo de integração com Streamlit
Substitui a chamada direta ao Bedrock pela API
"""
import streamlit as st
import requests
import base64

# Configuração
API_URL = "https://sua-api.execute-api.us-east-1.amazonaws.com"

st.set_page_config(
    page_title="Extração de Documentos - API",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Extração de Documentos via API")

# Sidebar
with st.sidebar:
    st.header("Configuração")
    
    api_url = st.text_input(
        "URL da API:",
        value=API_URL,
        help="URL da API Gateway retornada pelo Terraform"
    )
    
    doc_type = st.selectbox(
        "Tipo de Documento:",
        options=[
            "boleto",
            "fatura",
            "identidade",
            "certidao_imovel",
            "contrato",
            "nota_fiscal",
            "guia_imposto"
        ]
    )
    
    uploaded_file = st.file_uploader(
        "Selecione o PDF:",
        type=["pdf"]
    )

# Main
if uploaded_file:
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📄 Documento")
        
        # Exibe PDF
        pdf_bytes = uploaded_file.read()
        base64_pdf = base64.b64encode(pdf_bytes).decode('utf-8')
        pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="600" type="application/pdf"></iframe>'
        st.markdown(pdf_display, unsafe_allow_html=True)
    
    with col2:
        st.subheader("🤖 Extração")
        
        if st.button("🚀 Processar", type="primary", use_container_width=True):
            with st.spinner("Processando documento..."):
                try:
                    # Chama a API
                    response = requests.post(
                        f"{api_url}/extract?type={doc_type}",
                        headers={'Content-Type': 'application/pdf'},
                        data=base64_pdf,
                        timeout=60
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        if result.get('success'):
                            st.success("✅ Documento processado com sucesso!")
                            
                            # Exibe dados
                            st.json(result['data'])
                            
                            # Exibe em tabela
                            st.markdown("### 📊 Dados Extraídos")
                            st.dataframe(
                                data=[result['data']],
                                use_container_width=True
                            )
                            
                            # Localização S3
                            if 's3_location' in result:
                                st.info(f"📦 Salvo em: {result['s3_location']}")
                        else:
                            st.error(f"❌ Erro: {result.get('error', 'Erro desconhecido')}")
                    else:
                        st.error(f"❌ Erro HTTP {response.status_code}: {response.text}")
                
                except requests.exceptions.Timeout:
                    st.error("⏱️ Timeout - documento muito grande ou processamento demorado")
                except requests.exceptions.ConnectionError:
                    st.error("🔌 Erro de conexão - verifique a URL da API")
                except Exception as e:
                    st.error(f"❌ Erro: {str(e)}")
else:
    st.info("👈 Selecione um documento na barra lateral para começar")

# Footer
st.markdown("---")
st.markdown("""
**Dica:** Esta interface usa a API serverless. Você pode:
- Processar múltiplos documentos simultaneamente
- Integrar com outros sistemas via API REST
- Adicionar novos tipos de documentos sem alterar código
""")
