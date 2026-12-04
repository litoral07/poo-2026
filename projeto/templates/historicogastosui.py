import pandas as pd
import streamlit as st
 
from service import Service
 
 
class HistoricoGastosUI:
    @staticmethod
    def main():
        st.header("Meu Histórico de Gastos")
 
        historico, total = Service.cliente_historico_gastos(
            st.session_state["usuario_id"]
        )
        if not historico:
            st.info("Você ainda não tem serviços realizados.")
            return
 
        dados = []
        for horario, servico, profissional in historico:
            dados.append({
                "Data e hora": horario.get_data().strftime("%d/%m/%Y %H:%M"),
                "Serviço": servico.get_descricao() if servico else "Não informado",
                "Profissional": (
                    profissional.get_nome() if profissional else "Não informado"
                ),
                "Valor (R$)": f"{servico.get_valor():.2f}" if servico else "-",
            })
 
        valor = f"{total:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
        st.metric("Total gasto", f"R$ {valor}")
        st.dataframe(pd.DataFrame(dados), hide_index=True)
 