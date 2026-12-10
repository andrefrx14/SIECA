# SIECA
Sistema Integrado de Eventos Comunitários e Acadêmicos

## Como rodar o projeto

### Pré-requisitos
- **Python 3.10+** instalado na máquina
- **Git** (opcional, para clonar o repositório)

### Passo a passo

1. **Clone o repositório e acesse a pasta da aplicação:**
   ```bash
   git clone [https://github.com/andrefrx14/SIECA.git](https://github.com/andrefrx14/SIECA.git)
   cd SIECA/projeto-eventos
   ```

2. **(Opcional) Crie e ative um ambiente virtual:**
   - **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS / Git Bash:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Inicie o servidor Flask:**
   ```bash
   python app.py
   ```

5. **Acesse no navegador:**
   Abra `http://127.0.0.1:5000` para iniciar pela tela de cadastro.
