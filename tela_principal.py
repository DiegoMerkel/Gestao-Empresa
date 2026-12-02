import customtkinter as ctk
from config import CENTROS_CUSTO


class TelaPrincipalFrame(ctk.CTkFrame):
    def __init__(self, master, usuario: dict, codigo_cc: str, ao_voltar_login):
        super().__init__(master, fg_color="#F0F2F5")
        self.usuario = usuario
        self.codigo_cc = codigo_cc
        self.ao_voltar_login = ao_voltar_login

        self.info_cc = CENTROS_CUSTO[codigo_cc]
        self.cor_cc = "#2563EB" if codigo_cc == "CC_01" else "#0D9488"
        self.botoes_menu = {}

        self._construir_interface()
        self.selecionar_modulo("administrativo")

    def _construir_interface(self):
        # Barra Lateral (Menu)
        sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#E2E8F0"
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # Cabeçalho do Centro de Custo
        badge_cc = ctk.CTkFrame(sidebar, fg_color=self.cor_cc, corner_radius=8)
        badge_cc.pack(fill="x", padx=16, pady=(20, 8))

        ctk.CTkLabel(
            badge_cc,
            text="CENTRO DE CUSTO",
            font=ctk.CTkFont(size=10, weight="bold"),
            text_color="#E0F2FE"
        ).pack(pady=(8, 0))

        ctk.CTkLabel(
            badge_cc,
            text=self.info_cc["nome"].upper(),
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="#FFFFFF"
        ).pack(pady=(0, 8))

        ctk.CTkLabel(
            sidebar,
            text=f"Usuário: {self.usuario['nome']}",
            font=ctk.CTkFont(size=12),
            text_color="#475569"
        ).pack(pady=(4, 16), padx=16, anchor="w")

        ctk.CTkFrame(sidebar, height=1, fg_color="#E2E8F0").pack(fill="x", padx=16, pady=(0, 16))

        # Botões dos Módulos
        opcoes = [
            ("administrativo", "📊  Gestão Administrativa"),
            ("orcamento", "📄  Orçamento"),
            ("maquinas", "⚙️  Gestão de Máquinas")
        ]

        for chave, titulo in opcoes:
            btn = ctk.CTkButton(
                sidebar,
                text=titulo,
                anchor="w",
                height=42,
                corner_radius=8,
                font=ctk.CTkFont(size=13, weight="bold"),
                fg_color="transparent",
                text_color="#334155",
                hover_color="#F1F5F9",
                command=lambda c=chave: self.selecionar_modulo(c)
            )
            btn.pack(fill="x", padx=14, pady=4)
            self.botoes_menu[chave] = btn

        # Rodapé da barra lateral
        ctk.CTkButton(
            sidebar,
            text="⇄  Trocar Centro de Custo / Sair",
            height=38,
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color="#F1F5F9",
            text_color="#334155",
            hover_color="#E2E8F0",
            command=self.ao_voltar_login
        ).pack(side="bottom", fill="x", padx=14, pady=18)

        # Área Dinâmica à Direita
        self.area_conteudo = ctk.CTkFrame(self, fg_color="#F0F2F5", corner_radius=0)
        self.area_conteudo.pack(side="right", fill="both", expand=True, padx=20, pady=20)

    def selecionar_modulo(self, chave_modulo: str):
        for chave, btn in self.botoes_menu.items():
            if chave == chave_modulo:
                btn.configure(fg_color=self.cor_cc, text_color="#FFFFFF", hover_color=self.cor_cc)
            else:
                btn.configure(fg_color="transparent", text_color="#334155", hover_color="#F1F5F9")

        for widget in self.area_conteudo.winfo_children():
            widget.destroy()

        # Card branco limpo onde cada módulo será carregado
        card_modulo = ctk.CTkFrame(
            self.area_conteudo,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#CBD5E1"
        )
        card_modulo.pack(fill="both", expand=True)

        titulos = {
            "administrativo": ("Gestão Administrativa", "Módulo financeiro, contas a pagar/receber e fluxo de caixa."),
            "orcamento": ("Orçamento", "Criação, consulta e geração de PDF de orçamentos para clientes."),
            "maquinas": ("Gestão de Máquinas", "Cadastro de equipamentos, histórico e ordens de manutenção.")
        }

        titulo, subtitulo = titulos[chave_modulo]

        ctk.CTkLabel(
            card_modulo,
            text=f"{titulo} — {self.info_cc['nome']}",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#0F172A"
        ).pack(anchor="w", padx=24, pady=(22, 4))

        ctk.CTkLabel(
            card_modulo,
            text=subtitulo,
            font=ctk.CTkFont(size=13),
            text_color="#64748B"
        ).pack(anchor="w", padx=24, pady=(0, 16))

        ctk.CTkFrame(card_modulo, height=1, fg_color="#E2E8F0").pack(fill="x", padx=24)

        ctk.CTkLabel(
            card_modulo,
            text="Área pronta para receber os formulários e tabelas deste módulo.",
            font=ctk.CTkFont(size=13),
            text_color="#94A3B8"
        ).pack(expand=True)
