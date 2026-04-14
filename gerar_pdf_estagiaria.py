from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


def criar_pdf(nome_arquivo: str = "rotina_estagiaria_1.pdf") -> None:
    """Gera um PDF em formato paisagem (A4) com rotina semanal da Estagiária 1."""
    doc = SimpleDocTemplate(
        nome_arquivo,
        pagesize=landscape(A4),
        leftMargin=1.5 * cm,
        rightMargin=1.5 * cm,
        topMargin=1.2 * cm,
        bottomMargin=1.2 * cm,
    )

    styles = getSampleStyleSheet()

    estilo_titulo = ParagraphStyle(
        "Titulo",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=30,
        textColor=colors.HexColor("#1F3A93"),
        alignment=1,
        spaceAfter=8,
    )

    estilo_subtitulo = ParagraphStyle(
        "Subtitulo",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=14,
        textColor=colors.HexColor("#34495E"),
        alignment=1,
        spaceAfter=14,
    )

    estilo_secao = ParagraphStyle(
        "Secao",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=11,
        textColor=colors.HexColor("#2C3E50"),
        leading=14,
    )

    elementos = [
        Paragraph("MIND CONSULTORIA", estilo_titulo),
        Paragraph("ESTAGIÁRIA 1 – FUNÇÃO E ROTINA SEMANAL", estilo_subtitulo),
        Paragraph(
            "<b>Funções:</b> Divulgação, Análise, Fluxo, Entrevista e Supervisão",
            estilo_secao,
        ),
        Spacer(1, 0.6 * cm),
    ]

    tabela_dados = [
        ["SEGUNDA", "TERÇA", "QUARTA", "QUINTA", "SEXTA"],
        [
            "• Analisar candidatos\n"
            "• Enviar testes\n"
            "• Entrevistas\n"
            "• Preparar agenda do dia seguinte",
            "• Analisar testes\n"
            "• Aprovar candidatos\n"
            "• Enviar para Estagiária 2\n"
            "• Entrevistas\n"
            "• Preparar agenda do dia seguinte",
            "• Entrevistas\n"
            "• Encaminhar para Kéle\n"
            "• Preparar agenda do dia seguinte",
            "• Entrevistas\n"
            "• Estagiária 2 acompanha\n"
            "• Encaminhar para Kéle\n"
            "• Preparar agenda do dia seguinte",
            "• Entrevistas\n"
            "• Finalizar candidatos\n"
            "• Estagiária 2 acompanha\n"
            "• Encaminhar para Kéle\n"
            "• Preparar agenda do dia seguinte",
        ],
    ]

    largura_coluna = (landscape(A4)[0] - doc.leftMargin - doc.rightMargin) / 5

    tabela = Table(tabela_dados, colWidths=[largura_coluna] * 5, rowHeights=[1.2 * cm, 10.5 * cm])

    cores_colunas = [
        colors.HexColor("#FDEDEC"),
        colors.HexColor("#EBF5FB"),
        colors.HexColor("#EAFAF1"),
        colors.HexColor("#FEF9E7"),
        colors.HexColor("#F4ECF7"),
    ]

    estilos_tabela = [
        ("BACKGROUND", (0, 0), (4, 0), colors.HexColor("#1F3A93")),
        ("TEXTCOLOR", (0, 0), (4, 0), colors.white),
        ("FONTNAME", (0, 0), (4, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (4, 0), 11),
        ("ALIGN", (0, 0), (4, 0), "CENTER"),
        ("VALIGN", (0, 0), (4, 1), "TOP"),
        ("FONTNAME", (0, 1), (4, 1), "Helvetica"),
        ("FONTSIZE", (0, 1), (4, 1), 10),
        ("LEADING", (0, 1), (4, 1), 14),
        ("LEFTPADDING", (0, 1), (4, 1), 10),
        ("RIGHTPADDING", (0, 1), (4, 1), 10),
        ("TOPPADDING", (0, 1), (4, 1), 10),
        ("GRID", (0, 0), (4, 1), 1, colors.HexColor("#D5D8DC")),
        ("BOX", (0, 0), (4, 1), 1.2, colors.HexColor("#AEB6BF")),
    ]

    for i, cor in enumerate(cores_colunas):
        estilos_tabela.append(("BACKGROUND", (i, 1), (i, 1), cor))

    tabela.setStyle(TableStyle(estilos_tabela))
    elementos.append(tabela)

    doc.build(elementos)


if __name__ == "__main__":
    criar_pdf()
    print("PDF gerado com sucesso: rotina_estagiaria_1.pdf")
