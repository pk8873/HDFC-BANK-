import io
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage
from .forms import ApplicationForm
from .models import Application


def home(request):
    return apply(request)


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
    document = SimpleDocTemplate(
        buffer, pagesize=A4, rightMargin=20*mm, leftMargin=20*mm,
        topMargin=18*mm, bottomMargin=18*mm,
        title="FormSaathi submission record",
    )
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="BrandTitle", parent=styles["Title"], fontName="Helvetica-Bold",
                              fontSize=20, leading=24, textColor=colors.HexColor("#17334b"),
                              alignment=TA_CENTER, spaceAfter=5))
    styles.add(ParagraphStyle(name="SmallNote", parent=styles["BodyText"], fontSize=8,
                              leading=11, textColor=colors.HexColor("#647789")))
    styles.add(ParagraphStyle(name="CellText", parent=styles["BodyText"], fontSize=9, leading=13))
    story = [
        Paragraph("FormSaathi", styles["BrandTitle"]),
        Paragraph("INDEPENDENT CAREER SUPPORT · SUBMISSION RECORD", styles["SmallNote"]),
        Spacer(1, 8*mm),
        Paragraph("Your details have been received", styles["Heading2"]),
        Paragraph("Reference ID: <b>%s</b>" % application.application_id, styles["BodyText"]),
        Spacer(1, 5*mm),
    ]

    profile = Paragraph(
        "<b>%s</b><br/>%s<br/>%s" % (
            application.full_name.replace("&", "&amp;"),
            application.email.replace("&", "&amp;"),
            application.phone,
        ),
        styles["BodyText"],
    )
    if application.candidate_photo:
        try:
            application.candidate_photo.open("rb")
            photo_bytes = io.BytesIO(application.candidate_photo.read())
            application.candidate_photo.close()
            photo = RLImage(photo_bytes, width=28*mm, height=34*mm, kind="proportional")
            profile_table = Table([[profile, photo]], colWidths=[125*mm, 35*mm])
            profile_table.setStyle(TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ALIGN", (1, 0), (1, 0), "RIGHT"),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#dce5eb")),
                ("PADDING", (0, 0), (-1, -1), 8),
            ]))
            story.append(profile_table)
        except (OSError, ValueError):
            story.append(profile)
    else:
        story.append(profile)

    rows = [
        ["Service requested", application.get_purpose_display()],
        ["Additional information", application.message or "Not provided"],
        ["Submission date", application.created_at.strftime("%d-%m-%Y %I:%M %p")],
        ["Resume attached", "Yes" if application.resume else "No"],
        ["Submission status", "Received by FormSaathi"],
    ]
    detail_table = Table(
        [[Paragraph("<b>%s</b>" % label, styles["CellText"]), Paragraph(str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"), styles["CellText"])] for label, value in rows],
        colWidths=[48*mm, 112*mm],
    )
    detail_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#f1f5f7")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#dce5eb")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.extend([Spacer(1, 6*mm), detail_table, Spacer(1, 9*mm)])
    story.append(Paragraph(
        "<b>Important:</b> This is only a record that information was submitted to FormSaathi, "
        "an independent service. It is NOT an HDFC Bank application, employer acknowledgement, "
        "job offer, selection confirmation or guarantee of employment. FormSaathi is not affiliated "
        "with HDFC Bank or any employer. No recruitment fee or payment was collected through this form.",
        styles["SmallNote"],
    ))
    document.build(story)
    response = HttpResponse(buffer.getvalue(), content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="FormSaathi-Receipt-%s.pdf"' % application.application_id
    return response
