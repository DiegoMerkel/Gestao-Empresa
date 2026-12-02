# MEMÓRIA DO PROJETO - SISTEMA DE GESTÃO INTEGRADA

## 1. Regras Obrigatórias de Fluxo e Entrega
- **NUNCA escrever blocos de código `.py` diretamente nas mensagens do chat.**
- **Sempre gerar os arquivos prontos para download** (`.py` ou `.md`), acompanhados apenas de um resumo curto em tópicos do que foi criado ou alterado.
- **Limite por resposta:** Gerar no máximo **5 arquivos por envio** para evitar cortes nos links de download.
- **Idioma:** Todo o código, variáveis, tabelas, mensagens e documentação em **Português (Brasil)** usando padrão `snake_case`.
- **Atualização automática via GitHub:** Sempre que precisar consultar o estado exato de qualquer arquivo do projeto, utilizar a ferramenta de leitura/navegação nas URLs Raw listadas na Seção 2.

---

## 2. Repositório GitHub e Links Diretos (Raw)
- **Repositório Principal:** `https://github.com/DiegoMerkel/Gestao-Empresa`
- **Arquivos no Repositório (URLs Raw):**
  - `MEMORIA_PROJETO.md`: `https://raw.githubusercontent.com/DiegoMerkel/Gestao-Empresa/refs/heads/main/MEMORIA_PROJETO.md`
  - `README.md`: `https://raw.githubusercontent.com/DiegoMerkel/Gestao-Empresa/refs/heads/main/README.md`
  - `config.py`: `https://raw.githubusercontent.com/DiegoMerkel/Gestao-Empresa/refs/heads/main/config.py`
  - `lock_manager.py`: `https://raw.githubusercontent.com/DiegoMerkel/Gestao-Empresa/refs/heads/main/lock_manager.py`
  - `auth_db.py`: `https://raw.githubusercontent.com/DiegoMerkel/Gestao-Empresa/refs/heads/main/auth_db.py`
  - `tela_login.py`: `https://raw.githubusercontent.com/DiegoMerkel/Gestao-Empresa/refs/heads/main/tela_login.py`
  - `tela_principal.py`: `https://raw.githubusercontent.com/DiegoMerkel/Gestao-Empresa/refs/heads/main/tela_principal.py`
  - `main.py`: `https://raw.githubusercontent.com/DiegoMerkel/Gestao-Empresa/refs/heads/main/main.py`

*(Nota de Segurança: Nunca subir arquivos `.db`, `.lock` ou dados sensíveis para o repositório público).*

---

## 3. Visão Geral e Arquitetura
- **Objetivo:** Sistema desktop modular para gestão empresarial dividido em **Gestão Administrativa**, **Orçamentos** e **Gestão de Máquinas**.
- **Stack Tecnológica:** Python 3.12 + `customtkinter` (interface gráfica) + `reportlab` (geração de PDFs) + `sqlite3` (banco de dados).
- **Centros de Custo (Bancos Independentes):**
  - `CC_01`: **SP Lasercut** -> arquivo `dados_sp_lasercut.db` / trava `trava_sp_lasercut.lock`
  - `CC_02`: **Movile** -> arquivo `dados_movile.db` / trava `trava_movile.lock`
- **Controle de Concorrência (OneDrive):** Toda operação de escrita (`INSERT`, `UPDATE`, `DELETE`) nos bancos de dados dos centros de custo deve obrigatoriamente usar `with TravaOneDrive(codigo_cc):` para evitar conflitos de sincronização entre computadores.

---

## 4. Identidade Visual Oficial (Aprovada)
- **Modo Global:** `ctk.set_appearance_mode("Light")`
- **Paleta de Cores:**
  - Painel Institucional / Sidebar Escura: `#0F172A` (hover `#1E293B`)
  - Fundo Principal / Área de Trabalho: `#F8FAFC` / `#F0F2F5`
  - Cartões e Superfícies Internas: `#FFFFFF` com borda `#E2E8F0` ou `#CBD5E1`
  - Texto Principal: `#0F172A` | Texto Secundário: `#475569` / `#64748B`
  - Destaque `CC_01` (**SP Lasercut**): Azul `#1D4ED8` / `#2563EB`
  - Destaque `CC_02` (**Movile**): Verde-azulado `#0F766E` / `#0D9488`
- **Proporções Definidas:**
  - Janela principal: `1150x700` (mínimo `950x600`).
  - `tela_login.py`: Split-screen com painel esquerdo fixo em `260px` (`#0F172A`), botão de pasta compartilhada no topo direito, cartão central (`420px`) com título `"Acesso ao Sistema"`, seletor pílula `"Entrar"` / `"Cadastrar"` com fonte `#0F172A` quando inativo, e após login exibe seleção de Centro de Custo + links `"Trocar Usuário"` e `"Sair da conta"`.
  - `tela_principal.py`: Sidebar lateral (`240px`) com badge do centro de custo ativo, nome do usuário (`self.usuario['nome_completo']` ou `self.usuario['nome']`), botões de navegação (`administrativo`, `orcamento`, `maquinas`), botão de troca/saída no rodapé e área dinâmica à direita.

---

## 5. Mapa de Arquivos, Classes e Funções Existentes
1. **`config.py`** `[CONCLUÍDO]`
   - `CENTROS_CUSTO`: dicionário com `"CC_01"` e `"CC_02"`.
   - `PASTA_RELATORIOS_TEMP`: `Documents/Relatorios_Gestao`.
   - `salvar_pasta_compartilhada(caminho: str)` / `carregar_pasta_compartilhada() -> str`
   - `obter_caminho_db(codigo_cc: str) -> str` / `obter_caminho_lock(codigo_cc: str) -> str`
   - `obter_caminho_db_usuarios() -> str` / `obter_caminho_lock_usuarios() -> str`
2. **`lock_manager.py`** `[CONCLUÍDO]`
   - `TravaOneDrive(codigo_cc: str)`: gerenciador de contexto (`with`) com espera, expiração de trava (`35s`) e atraso pós-gravação (`1.5s`).
   - `ErroConcorrenciaOneDrive`: exceção para tempo esgotado de fila.
3. **`auth_db.py`** `[CONCLUÍDO]`
   - `TravaUsuarios(caminho_db: str)`: trava exclusiva para `usuarios_sistema.db`.
   - `inicializar_banco_usuarios()`
   - `cadastrar_usuario(nome_completo: str, usuario: str, senha: str) -> tuple[bool, str]`
   - `autenticar_usuario(usuario: str, senha: str) -> tuple[bool, str, dict | None]` (retorna `{"id", "nome_completo", "usuario"}`).
4. **`tela_login.py`** `[CONCLUÍDO]`
   - `TelaLoginFrame(master, ao_iniciar_sistema)`: chama `ao_iniciar_sistema(usuario_dict, codigo_cc)`.
5. **`tela_principal.py`** `[CONCLUÍDO - ESTRUTURA BASE]`
   - `TelaPrincipalFrame(master, usuario: dict, codigo_cc: str, ao_voltar_login)`: possui `selecionar_modulo(chave_modulo: str)` para `"administrativo"`, `"orcamento"` e `"maquinas"`.
6. **`main.py`** `[CONCLUÍDO]`
   - `AppGestao(ctk.CTk)`: gerencia troca entre `TelaLoginFrame` e `TelaPrincipalFrame`.

---

## 6. Próximas Etapas (Backlog)
- [ ] **Etapa 1 - Módulo Gestão Administrativa (`mod_administrativo.py` + `database.py`):** Criar tabelas SQLite por centro de custo, formulários de lançamentos financeiros/administrativos, listagem com filtros, geração de PDF com ReportLab e integração na `tela_principal.py`.
- [ ] **Etapa 2 - Módulo Orçamento (`mod_orcamentos.py`):** Cadastro de orçamentos, itens/serviços, status e exportação em PDF profissional.
- [ ] **Etapa 3 - Módulo Gestão de Máquinas (`mod_maquinas.py`):** Cadastro de máquinas, ordens de manutenção preventiva/corretiva, custos e histórico em PDF.
