from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models import Report
from database import get_db
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from io import BytesIO
import uuid
from datetime import datetime

router = APIRouter()

def create_income_pdf(report_uuid: str, report_data: dict) -> bytes:
    """
    Generate a PDF document from report data
    """
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom paragraph style for title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=20,
        spaceAfter=30,
        alignment=1  # Center alignment
    )
    
    story = []
    
    # Title
    title = Paragraph("Self-Employed Income Verification Report", title_style)
    story.append(title)
    
    # Report info box
    period = report_data.get("period", {})
    story.append(Paragraph(f"Report ID: {report_uuid}", styles['Normal']))
    story.append(Paragraph(f"Period: {period.get('from', 'N/A')} to {period.get('to', 'N/A')}", styles['Normal']))
    story.append(Spacer(1, 20))
    
    # Income summary
    income_summary = report_data.get("income_summary", {})
    
    # Income details table
    data = [
        ["Item", "Amount", "Description"],
        ["Total Income", f"${income_summary.get('total_income', 0):,.2f}", "Aggregate income for period"],
        ["Income Sources", ", ".join(income_summary.get('income_sources', [])), "Verified sources"],
        ["Business Type", income_summary.get("business_type", "N/A"), "Category"]
    ]
    
    table = Table(data, colWidths=[2*inch, 2*inch, 3*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    story.append(table)
    story.append(Spacer(1, 20))
    
    # Certification
    now = datetime.now().strftime("%B %d, %Y")
    story.append(Paragraph("Certification", styles['Heading2']))
    story.append(Paragraph(
        f"I hereby certify that the information contained in this report is accurate and complete.",
        styles['Normal']
    ))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph(f"Generated on: {now}", styles['Normal']))
    
    # Build PDF
    doc.build(story)
    
    pdf_bytes = buffer.getvalue()
    buffer.close()
    
    return pdf_bytes

@router.get("/generate-pdf/{report_uuid}")
async def generate_pdf(report_uuid: str, db: Session = Depends(get_db)):
    """
    Stream PDF report based on report UUID
    """
    report = db.query(Report).filter(
        Report.uuid == report_uuid
    ).first()
    
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    
    # Fetch sanitized report data
    from routes.reports import get_report_by_uuid
    report_data = await get_report_by_uuid(report_uuid, db)
    
    # Generate PDF
    pdf_bytes = create_income_pdf(report_uuid, report_data)
    
    from fastapi.responses import StreamingResponse
    
    return StreamingResponse(
        BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=income-report-{report_uuid[:8]}.pdf"}
    )