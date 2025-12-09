# patients/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.db.models import Q
import json

from .models import Patient, TriageAssessment
from .forms import TriageAssessmentForm
from .forms import PatientForm


def dashboard(request):
    # นับจำนวนผู้ป่วยตามระดับความเร่งด่วนปัจจุบัน
    total_patients = Patient.objects.count()
    stable_count   = Patient.objects.filter(triage_level="LOW").count()
    observe_count  = Patient.objects.filter(triage_level="MEDIUM").count()
    critical_count = Patient.objects.filter(triage_level="HIGH").count()

    # เคสที่ควรโฟกัส (เร่งด่วน/วิกฤต)
    urgent_patients = (
        Patient.objects
        .filter(triage_level__in=["MEDIUM", "HIGH"])
        .order_by("-triages__created_at")
        .distinct()
    )

    # ประวัติการประเมินล่าสุด 10 รายการ (ทุกคน)
    latest_triages = (
        TriageAssessment.objects
        .select_related("patient")
        .order_by("-created_at")[:10]
    )

    context = {
        "total_patients": total_patients,
        "stable_count": stable_count,
        "observe_count": observe_count,
        "critical_count": critical_count,
        "urgent_patients": urgent_patients,
        "latest_triages": latest_triages,
    }
    return render(request, "patients/dashboard.html", context)


def patient_list(request):
    # ดึงค่าค้นหา / สถานะจาก URL
    q = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()

    # ดึงผู้ป่วยทั้งหมดก่อน
    patients = Patient.objects.all().order_by("first_name_th", "last_name_th")

    # ฟิลเตอร์ชื่อ + เลขบัตร
    if q:
        patients = patients.filter(
            Q(first_name_th__icontains=q) |
            Q(last_name_th__icontains=q) |
            Q(citizen_id__icontains=q)
        )

    # ฟิลเตอร์สถานะอาการ
    if status:
        patients = patients.filter(status=status)

    context = {
        "patients": patients,
        "q": q,
        "status": status,
    }
    return render(request, "patients/patient_list.html", context)


def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)

    # ดึงประวัติการประเมินทั้งหมด (ใหม่ → เก่า)
    triages = patient.triages.order_by("-created_at")

    # อาการล่าสุด (เอาไว้โชว์ด้านบนสั้น ๆ)
    latest_triage = triages.first()

    context = {
        "patient": patient,
        "triages": triages,
        "latest_triage": latest_triage,
    }
    return render(request, "patients/patient_detail.html", context)


def patient_map(request):
    return render(request, "patients/patient_map.html")


def patient_locations_api(request):
    qs = Patient.objects.filter(latitude__isnull=False, longitude__isnull=False)
    data = [
        {
            "id": p.id,
            # ถ้าอยากใช้ชื่อเต็มแบบสั้น ๆ
            "full_name": f"{p.title_th}{p.first_name_th} {p.last_name_th}",
            "latitude": p.latitude,
            "longitude": p.longitude,
        }
        for p in qs
    ]
    return JsonResponse(data, safe=False)


def patient_create(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save()
            messages.success(request, "บันทึกผู้ป่วยใหม่เรียบร้อยแล้ว")
            return redirect("patients:patient_detail", pk=patient.pk)
    else:
        form = PatientForm()
    return render(
        request,
        "patients/patient_form.html",
        {"form": form, "mode": "create"},
    )


def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            patient = form.save()
            messages.success(request, "แก้ไขข้อมูลผู้ป่วยเรียบร้อยแล้ว")
            return redirect("patients:patient_detail", pk=patient.pk)
    else:
        form = PatientForm(instance=patient)
    return render(
        request,
        "patients/patient_form.html",
        {"form": form, "mode": "edit", "patient": patient},
    )


@csrf_exempt
def update_patient_location(request):
    """
    ใช้โดยอุปกรณ์ IoT เพื่ออัปเดตตำแหน่งผู้ป่วย
    รับ JSON: { "patient_id": 1, "latitude": 16.44, "longitude": 102.83 }
    """
    if request.method != "POST":
        return JsonResponse({"detail": "Method not allowed"}, status=405)

    try:
        data = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return JsonResponse({"detail": "Invalid JSON"}, status=400)

    patient_id = data.get("patient_id")
    latitude = data.get("latitude")
    longitude = data.get("longitude")

    if not patient_id or latitude is None or longitude is None:
        return JsonResponse(
            {"detail": "patient_id, latitude, longitude จำเป็นต้องมี"},
            status=400,
        )

    try:
        patient = Patient.objects.get(id=patient_id)
    except Patient.DoesNotExist:
        return JsonResponse({"detail": "ไม่พบผู้ป่วย"}, status=404)

    patient.latitude = latitude
    patient.longitude = longitude
    patient.save()

    return JsonResponse({"status": "ok"})

def triage_create(request, pk):
    patient = get_object_or_404(Patient, pk=pk)

    if request.method == "POST":
        form = TriageAssessmentForm(request.POST)
        if form.is_valid():
            triage = form.save(commit=False)
            triage.patient = patient
            triage.save()
            messages.success(request, "บันทึกการประเมินอาการเรียบร้อยแล้ว")
            return redirect("patients:patient_detail", pk=patient.pk)
    else:
        form = TriageAssessmentForm()

    return render(
        request,
        "patients/triage_form.html",
        {"patient": patient, "form": form},
    )

def triage_create(request, pk):
    patient = get_object_or_404(Patient, pk=pk)

    if request.method == "POST":
        form = TriageAssessmentForm(request.POST)
        if form.is_valid():
            triage = form.save(commit=False)
            triage.patient = patient
            triage.save()

            messages.success(request, "บันทึกการประเมินอาการเรียบร้อยแล้ว")
            # 🔥 สำคัญ: ใช้ namespace 'patients:patient_detail'
            return redirect("patients:patient_detail", pk=patient.pk)
    else:
        form = TriageAssessmentForm()

    return render(
        request,
        "patients/triage_form.html",
        {"patient": patient, "form": form},
    )