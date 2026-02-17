const API_URL = 'API_ENDPOINT_PLACEHOLDER';
let currentPdfBytes = null;

// Função para converter arquivo para base64
function fileToBase64(file) {
    return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => {
            const bytes = new Uint8Array(reader.result);
            let binary = '';
            const chunkSize = 0x8000;
            for (let i = 0; i < bytes.length; i += chunkSize) {
                const chunk = bytes.subarray(i, Math.min(i + chunkSize, bytes.length));
                binary += String.fromCharCode.apply(null, chunk);
            }
            resolve(btoa(binary));
        };
        reader.onerror = reject;
        reader.readAsArrayBuffer(file);
    });
}

// Preview do PDF quando selecionado
document.getElementById('fileInput').addEventListener('change', function(e) {
    const file = e.target.files[0];
    if (file) {
        document.getElementById('fileName').textContent = `Arquivo: ${file.name}`;
        
        const reader = new FileReader();
        reader.onload = function(event) {
            currentPdfBytes = event.target.result;
            
            // Converte para base64 de forma eficiente
            const bytes = new Uint8Array(currentPdfBytes);
            let binary = '';
            const chunkSize = 0x8000; // 32KB chunks
            for (let i = 0; i < bytes.length; i += chunkSize) {
                const chunk = bytes.subarray(i, Math.min(i + chunkSize, bytes.length));
                binary += String.fromCharCode.apply(null, chunk);
            }
            const base64 = btoa(binary);
            
            document.getElementById('pdfViewer').innerHTML = `
                <iframe src="data:application/pdf;base64,${base64}" width="100%" height="100%"></iframe>
            `;
        };
        reader.readAsArrayBuffer(file);
    }
});

async function extractData() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];
    
    if (!file) {
        alert('Por favor, selecione um arquivo PDF');
        return;
    }

    // Limite de 5MB (seguro para API Gateway)
    const maxSize = 5 * 1024 * 1024;
    if (file.size > maxSize) {
        displayError(`Arquivo muito grande (${(file.size / 1024 / 1024).toFixed(2)} MB). Máximo: 5 MB. Comprima o PDF ou use um arquivo menor.`);
        return;
    }

    const docType = document.getElementById('docType').value;
    const btn = document.getElementById('extractBtn');
    const loading = document.getElementById('loading');
    const resultBox = document.getElementById('resultBox');
    const initialMessage = document.getElementById('initialMessage');

    btn.disabled = true;
    loading.classList.add('show');
    resultBox.classList.remove('show');
    initialMessage.style.display = 'none';

    try {
        const base64 = await fileToBase64(file);
        
        const response = await fetch(`${API_URL}/extract?type=${docType}`, {
            method: 'POST',
            headers: {'Content-Type': 'text/plain'},
            body: base64
        });
        
        if (!response.ok) {
            const errorText = await response.text();
            throw new Error(`Erro ${response.status}: ${errorText}`);
        }
        
        const data = await response.json();

        if (data.success) {
            displaySuccess(data);
        } else {
            displayError(data.error || 'Erro desconhecido');
        }
    } catch (error) {
        console.error('Erro:', error);
        displayError(`${error.message || error}`);
    } finally {
        btn.disabled = false;
        loading.classList.remove('show');
    }
}

function displaySuccess(data) {
    const resultBox = document.getElementById('resultBox');
    
    let html = `
        <div class="success-badge">✅ Documento processado com sucesso!</div>
        
        <div class="json-display">
            <pre>${JSON.stringify(data.data, null, 2)}</pre>
        </div>

        <h3 style="margin-bottom: 15px;">📊 Dados Extraídos</h3>
        <table class="data-table">
            <thead>
                <tr>
                    <th>Campo</th>
                    <th>Valor</th>
                </tr>
            </thead>
            <tbody>
    `;

    for (const [key, value] of Object.entries(data.data)) {
        if (value !== null && typeof value !== 'object') {
            html += `
                <tr>
                    <td><strong>${key}</strong></td>
                    <td>${value}</td>
                </tr>
            `;
        } else if (typeof value === 'object' && value !== null) {
            html += `
                <tr>
                    <td><strong>${key}</strong></td>
                    <td>${JSON.stringify(value)}</td>
                </tr>
            `;
        }
    }

    html += `
            </tbody>
        </table>
    `;

    resultBox.innerHTML = html;
    resultBox.classList.add('show');
}

function displayError(errorMessage) {
    const resultBox = document.getElementById('resultBox');
    
    resultBox.innerHTML = `
        <div class="error-badge">❌ Erro ao processar documento</div>
        <p style="color: #ff4444;">${errorMessage}</p>
    `;
    
    resultBox.classList.add('show');
}
