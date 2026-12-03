import io
import html

from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, KeepTogether
from reportlab.lib.utils import ImageReader

from .forms import ApplicationForm
from .models import Application


def home(request):
    return render(request, "home.html")


def apply(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save()
            return redirect("status", application_id=application.application_id)
    else:
        form = ApplicationForm()
    return render(request, "apply.html", {"form": form})


def status(request, application_id):
    application = get_object_or_404(Application, application_id=application_id)
    return render(request, "status.html", {"application": application})


def receipt(request, application_id):
    application = get_object_or_404(Application, application_id=application_id)
    buffer = io.BytesIO()
    navy = colors.HexColor("#173b59")
    teal = colors.HexColor("#176b87")
    muted = colors.HexColor("#607484")
    line = colors.HexColor("#dce5eb")
    pale = colors.HexColor("#f2f6f8")
    document = SimpleDocTemplate(
        buffer, pagesize=A4, rightMargin=19 * mm, leftMargin=19 * mm,
        topMargin=17 * mm, bottomMargin=18 * mm,
        title="Banking Career Saathi - Candidate Profile Submission Receipt",
        author="Banking Career Saathi",
    )
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="ReceiptBrand", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=22, leading=26, textColor=navy, alignment=TA_LEFT, spaceAfter=2))
    styles.add(ParagraphStyle(name="ReceiptKicker", parent=styles["BodyText"], fontSize=7.5, leading=10, textColor=teal, spaceAfter=2))
    styles.add(ParagraphStyle(name="ReceiptHeading", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=13, leading=17, textColor=navy, spaceBefore=7, spaceAfter=7))
    styles.add(ParagraphStyle(name="ReceiptCell", parent=styles["BodyText"], fontName="Helvetica", fontSize=8.5, leading=12, textColor=colors.HexColor("#30475a")))
    styles.add(ParagraphStyle(name="ReceiptLabel", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=8, leading=11, textColor=muted))
    styles.add(ParagraphStyle(name="ReceiptNote", parent=styles["BodyText"], fontSize=7.5, leading=11, textColor=muted))
    styles.add(ParagraphStyle(name="ReceiptRef", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=10, leading=14, textColor=navy))

    def safe(value):
        return html.escape(str(value or "Not provided")).replace("\n", "<br/>")

    header = Table([[
        [Paragraph("Banking Career Saathi", styles["ReceiptBrand"]), Paragraph("INDEPENDENT CAREER SUPPORT · SUBMISSION RECEIPT", styles["ReceiptKicker"])],
        Paragraph("<b>RECORD STATUS</b><br/><font color='#26745f'>RECEIVED</font>", styles["ReceiptCell"]),
    ]], colWidths=[116 * mm, 45 * mm])
    header.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), pale), ("BOX", (0, 0), (-1, -1), 0.7, line),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11), ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    story = [header, Spacer(1, 6 * mm), Paragraph("Submission confirmation", styles["ReceiptHeading"])]
    ref_table = Table([[Paragraph("UNIQUE REFERENCE ID", styles["ReceiptLabel"]), Paragraph(safe(application.application_id), styles["ReceiptRef"])],
                       [Paragraph("SUBMITTED ON", styles["ReceiptLabel"]), Paragraph(safe(application.created_at.strftime("%d %B %Y, %I:%M %p")), styles["ReceiptCell"])]], colWidths=[45 * mm, 116 * mm])
    ref_table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.white), ("BOX", (0, 0), (-1, -1), 0.7, line), ("INNERGRID", (0, 0), (-1, -1), 0.35, line), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9), ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    story.extend([ref_table, Spacer(1, 5 * mm), Paragraph("Candidate details", styles["ReceiptHeading"])])

    profile = Paragraph("<b>%s</b><br/>%s<br/>Mobile: %s" % (safe(application.full_name), safe(application.email), safe(application.phone)), styles["ReceiptCell"])
    if application.candidate_photo:
        try:
            application.candidate_photo.open("rb")
            photo_bytes = application.candidate_photo.read()
            application.candidate_photo.close()
            photo = RLImage(ImageReader(io.BytesIO(photo_bytes)), width=27 * mm, height=36 * mm, kind="proportional")
            candidate_table = Table([[profile, photo]], colWidths=[125 * mm, 36 * mm])
            candidate_table.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.7, line), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (1, 0), (1, 0), "RIGHT"), ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9), ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
            story.append(candidate_table)
        except (OSError, ValueError, TypeError):
            story.append(profile)
    else:
        story.append(profile)

    story.append(Paragraph("Education, banking profile & role preferences", styles["ReceiptHeading"]))
    detail_rows = [
        ("Highest qualification", application.get_qualification_display() or "Not provided"),
        ("Course / stream", application.specialization),
        ("Passing year", application.graduation_year),
        ("Work experience", application.get_experience_display() or "Not provided"),
        ("Preferred role", application.preferred_role),
        ("Preferred banking role", application.get_banking_role_display()),
        ("Banking interest area", application.get_banking_area_display()),
        ("Banking / finance exposure", application.get_banking_exposure_display()),
        ("Customer service experience", application.get_customer_service_experience_display()),
        ("Preferred location", application.preferred_location),
        ("Computer / digital skills", application.computer_skills),
        ("Languages", application.languages_known),
        ("Other relevant skills", application.skills),
        ("Selected support service", application.get_purpose_display()),
        ("Additional message", application.message),
        ("Resume uploaded", "Yes" if application.resume else "No"),
        ("Photo uploaded", "Yes" if application.candidate_photo else "No"),
    ]
    detail_table = Table([[Paragraph(safe(label), styles["ReceiptLabel"]), Paragraph(safe(value), styles["ReceiptCell"])] for label, value in detail_rows], colWidths=[48 * mm, 113 * mm], repeatRows=0)
    detail_table.setStyle(TableStyle([("BACKGROUND", (0, 0), (0, -1), pale), ("GRID", (0, 0), (-1, -1), 0.4, line), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    story.extend([detail_table, Spacer(1, 6 * mm)])
    story.append(KeepTogether([
        Paragraph("Important information & recruitment safety", styles["ReceiptHeading"]),
        Paragraph(
            "This document confirms only that the above profile information was submitted to Banking Career Saathi. "
            "It is not a job application submitted to HDFC Bank or another employer, and it is not an interview call, "
            "employment offer, selection confirmation or job guarantee. Banking Career Saathi is independent and is not affiliated "
            with HDFC Bank or any employer. The ₹500 fee, if selected, is only for the independent Resume Review + Interview Preparation service and is not a recruitment fee. HDFC Bank states that it does not charge candidates at any stage of its 
            "recruitment or hiring process. Do not pay anyone for a job, interview or selection. Verify vacancies only "
            "through the employer's official careers website. Never share OTP, password, UPI PIN, ATM PIN or bank details.",
            styles["ReceiptNote"],
        ),
        Spacer(1, 3 * mm),
        Paragraph("Keep this reference ID for your own records. This receipt is computer-generated.", styles["ReceiptNote"]),
    ]))

    def page_footer(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(line)
        canvas.line(19 * mm, 13 * mm, A4[0] - 19 * mm, 13 * mm)
        canvas.setFont("Helvetica", 7)
        canvas.setFillColor(muted)
        canvas.drawString(19 * mm, 8 * mm, "Banking Career Saathi · Independent career support")
        canvas.drawRightString(A4[0] - 19 * mm, 8 * mm, "Page %s" % doc.page)
        canvas.restoreState()

    document.build(story, onFirstPage=page_footer, onLaterPages=page_footer)
    response = HttpResponse(buffer.getvalue(), content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="Banking Career Saathi-Profile-Receipt-%s.pdf"' % application.application_id
    response["X-Content-Type-Options"] = "nosniff"
    return response
