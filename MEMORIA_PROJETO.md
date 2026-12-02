# MEMÓRIA DO PROJETO - SISTEMA DE GESTÃO INTEGRADA

## 1. Visão Geral
Sistema modular em Python (`customtkinter` + `reportlab`) para gestão empresarial (**Gestão Administrativa**, **Orçamentos** e **Gestão de Máquinas**), operando com 2 Centros de Custo distintos (**SP Lasercut** e **Movile**) e sincronização via pasta compartilhada do OneDrive.

## 2. Regras de Arquitetura, Fluxo e Segurança
- **Repositório:** GitHub Público (apenas códigos `.py` e documentação `.md`; **NUNCA** subir bancos `.db`, arquivos `.lock` ou `config_local.json`).
- **Armazenamento de Dados:** Pasta compartilhada do OneDrive escolhida pelo usuário na tela inicial (salva localmente em `config_local.json`).
- **Separação de Dados:** 
  - Banco de usuários compartilhado: `usuarios_sistema.db`
  - Bancos independentes por Centro de Custo: `dados_sp_lasercut.db` (`CC_01`) e `dados_movile.db` (`CC_02`).
- **Controle de Concorrência (Anti-conflito OneDrive):** Uso obrigatório de arquivo de trava (`.lock`) com espera e atraso pós-gravação (`with TravaOneDrive(codigo_cc):`) antes de qualquer operação de escrita (`INSERT`, `UPDATE`, `DELETE`).
- **Regra de Entrega no Chat:** Sempre gerar os arquivos diretamente para download (sem poluir o chat com blocos longos de código) e gerar no máximo 5 arquivos por resposta.
- **Padrão de Código:** Tudo em Português (`snake_case` para funções/variáveis/tabelas e `PascalCase` para classes).

## 3. Identidade Visual Oficial (Aprovada)
- **Tema Global:** `Light` (`ctk.set_appearance_mode("Light")`).
- **Paleta de Cores:**
  - Fundo lateral / Painel institucional / Botões principais: `#0F172A` (Hover: `#1E293B`)
  - Fundo principal da área de trabalho: `#F8FAFC`
  - Cartões e formulários: `#FFFFFF` com borda `#CBD5E1` ou `#E2E8F0`
  - Textos principais: `#0F172A` | Textos secundários: `#475569` / `#64748B`
  - Destaque Centro de Custo 01 (`SP Lasercut`): `#1D4ED8`
  - Destaque Centro de Custo 02 (`Movile`): `#0F766E`
  - Botão de confirmação/cadastro alternativo: `#16A34A` (Hover: `#15803D`)
- **Tela Inicial (`tela_login.py`):** Layout split-screen com painel esquerdo escuro (`260px` de largura) contendo badge "SISTEMA INTEGRADO", título "Gestão Empresarial" e lista dos centros de custo; área direita clara com botão `📁 Pasta Compartilhada` no topo direito, cartão central com título "Acesso ao Sistema", seletor `Entrar / Cadastrar` ocupando toda a largura (`fill="x"`) e seleção pós-login de **SP Lasercut** e **Movile** com links de *Trocar Usuário* e *Sair da conta*.
- **Tela Principal (`tela_principal.py`):** Barra lateral fixa (`#0F172A`) com identificação do usuário, emblema do Centro de Custo ativo, menu lateral para alternar os 3 módulos dinamicamente no mesmo frame principal (`#F8FAFC`) e botão para trocar de Centro de Custo / sair.

## 4. Estrutura de Arquivos e Status
- `MEMORIA_PROJETO.md` -> [ATUALIZADO] Arquivo de contexto e memória do projeto.
- `config.py` -> [CONCLUÍDO] Configurações de caminhos, persistência da pasta OneDrive (`config_local.json`), centros de custo e tempos de atraso.
- `lock_manager.py` -> [CONCLUÍDO] Classe `TravaOneDrive` e exceção `ErroConcorrenciaOneDrive`.
- `auth_db.py` -> [CONCLUÍDO] Banco `usuarios_sistema.db` (tabela `usuarios`: `id`, `nome`, `usuario`, `senha_hash`, `criado_em` — sem campo cargo) com trava própria `trava_usuarios.lock`.
- `tela_login.py` -> [CONCLUÍDO E APROVADO] Tela inicial de autenticação, configuração da pasta OneDrive e seleção de Centro de Custo.
- `tela_principal.py` -> [CONCLUÍDO E APROVADO] Estrutura principal com menu lateral e troca dinâmica de frames.
- `main.py` -> [CONCLUÍDO] Ponto de entrada da aplicação (`AppGestao`).
- `database.py` -> [PRÓXIMO] Criação e conexão das tabelas SQLite de cada Centro de Custo (`CC_01` e `CC_02`).
- `mod_administrativo.py` -> [PENDENTE] Módulo de Gestão Administrativa (Financeiro, Cadastros e PDF).
- `mod_orcamentos.py` -> [PENDENTE] Módulo de Orçamentos e propostas em PDF.
- `mod_maquinas.py` -> [PENDENTE] Módulo de Gestão e Manutenção de Máquinas.
- `pdf_generator.py` -> [PENDENTE] Gerador de relatórios e documentos em PDF via `reportlab`.

## 5. Assinaturas de Funções e Classes Existentes
### `config.py`
- `CENTROS_CUSTO`: `{"CC_01": {"nome": "SP Lasercut", ...}, "CC_02": {"nome": "Movile", ...}}`
- `carregar_pasta_compartilhada() -> str`
- `salvar_pasta_compartilhada(caminho: str)`
- `obter_caminho_db(codigo_cc: str) -> str`
- `obter_caminho_lock(codigo_cc: str) -> str`
- `obter_caminho_db_usuarios() -> str`

### `lock_manager.py`
- `TravaOneDrive(codigo_cc: str)`: Gerenciador de contexto (`with TravaOneDrive("CC_01"):`)
- `ErroConcorrenciaOneDrive`

### `auth_db.py`
- `cadastrar_usuario(nome: str, usuario: str, senha: str) -> tuple[bool, str]`
- `autenticar_usuario(usuario: str, senha: str) -> tuple[bool, str, dict | None]`

### `tela_login.py`
- `TelaLoginFrame(master, ao_iniciar_sistema)` -> chama `ao_iniciar_sistema(dados_usuario, codigo_cc)`

### `tela_principal.py`
- `TelaPrincipalFrame(master, dados_usuario, codigo_cc, ao_voltar_login)`
