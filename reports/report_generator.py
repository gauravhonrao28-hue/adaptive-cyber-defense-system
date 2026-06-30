from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

def generate_report(
    attacks,
    filename="reports/security_report.pdf"
):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "Adaptive Cyber Defense Report",
            styles['Title']
        )
    )

    elements.append(
        Spacer(1,12)
    )

    for attack in attacks:

        elements.append(

            Paragraph(

                f"""
                IP: {attack['ip']}<br/>
                Risk: {attack['risk']}<br/>
                Action: {attack['action']}
                """,

                styles['BodyText']

            )

        )

    doc.build(elements)
    print("Report Generated")