# patients/forms.py
from django import forms
from .models import Patient
from .models import TriageAssessment


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = [
            # — ข้อมูลส่วนบุคคล —
            "citizen_id",
            "title_th",
            "first_name_th",
            "last_name_th",
            "title_en",
            "first_name_en",
            "last_name_en",
            "gender",
            "birth_date",
            "nationality",
            "birth_country",
            "birth_province",
            "occupation",
            "religion",
            "education_level",
            "marital_status",
            "blood_group",
            "allergy_history",
            "father_name",
            "mother_name",

            # — ข้อมูลการติดต่อ —
            "contact_house_no",
            "contact_village_no",
            "contact_soi",
            "contact_road",
            "contact_province",
            "contact_district",
            "contact_subdistrict",
            "contact_postcode",
            "phone_mobile_1",
            "phone_mobile_2",
            "phone_home",
            "phone_work",
            "email",

            # — ข้อมูลฉุกเฉิน —
            "emergency_name",
            "emergency_relation",
            "emergency_phone1",
            "emergency_phone2",
            "emergency_phone_home",
            "emergency_phone_work",
            "emergency_email",

            # — สถานะอาการ —
            "status",

            # — ทีมดูแล & นัดถัดไป —
            "primary_doctor",
            "primary_nurse",
            "next_appointment_date",
            "next_appointment_time",
            "next_appointment_note",
        ]

        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date"}),
            "allergy_history": forms.Textarea(attrs={"rows": 2}),
            "contact_province": forms.Select(),
            "contact_district": forms.Select(),
            "contact_subdistrict": forms.Select(),
            "next_appointment_date": forms.DateInput(attrs={"type": "date"}),
            "next_appointment_time": forms.TimeInput(attrs={"type": "time"}),
        }

        labels = {
            "citizen_id": "เลขบัตรประชาชน",
            "title_th": "คำนำหน้า",
            "first_name_th": "ชื่อ",
            "last_name_th": "นามสกุล",
            "title_en": "คำนำหน้า (อังกฤษ)",
            "first_name_en": "ชื่อ (อังกฤษ)",
            "last_name_en": "นามสกุล (อังกฤษ)",
            "gender": "เพศ",
            "birth_date": "วัน/เดือน/ปีเกิด",
            "nationality": "สัญชาติ",
            "birth_country": "ประเทศที่เกิด",
            "birth_province": "จังหวัดที่เกิด",
            "occupation": "อาชีพ",
            "religion": "ศาสนา",
            "education_level": "ระดับการศึกษาสูงสุด",
            "marital_status": "สถานะภาพสมรส",
            "blood_group": "หมู่เลือด",
            "allergy_history": "ประวัติการแพ้ (ยา/อาหาร/อื่น ๆ)",
            "father_name": "ชื่อ-นามสกุล บิดา",
            "mother_name": "ชื่อ-นามสกุล มารดา",

            "contact_house_no": "บ้านเลขที่ (ที่ติดต่อได้)",
            "contact_village_no": "หมู่ที่",
            "contact_soi": "ซอย",
            "contact_road": "ถนน",
            "contact_province": "จังหวัด",
            "contact_district": "อำเภอ/เขต",
            "contact_subdistrict": "ตำบล/แขวง",
            "contact_postcode": "รหัสไปรษณีย์",
            "phone_mobile_1": "เบอร์โทรศัพท์มือถือ #1",
            "phone_mobile_2": "เบอร์โทรศัพท์มือถือ #2",
            "phone_home": "เบอร์โทรศัพท์บ้าน",
            "phone_work": "เบอร์โทรศัพท์ที่ทำงาน",
            "email": "E-mail",

            "emergency_name": "ชื่อ-นามสกุล ผู้ติดต่อได้ในกรณีฉุกเฉิน",
            "emergency_relation": "เกี่ยวข้องเป็น",
            "emergency_phone1": "เบอร์โทรศัพท์มือถือ #1 (ฉุกเฉิน)",
            "emergency_phone2": "เบอร์โทรศัพท์มือถือ #2 (ฉุกเฉิน)",
            "emergency_phone_home": "เบอร์โทรศัพท์บ้าน (ฉุกเฉิน)",
            "emergency_phone_work": "เบอร์โทรศัพท์ที่ทำงาน (ฉุกเฉิน)",
            "emergency_email": "E-mail ผู้ติดต่อฉุกเฉิน",

            "status": "สถานะอาการ",

            "primary_doctor": "แพทย์ประจำผู้ป่วย",
            "primary_nurse": "พยาบาลผู้รับผิดชอบ",
            "next_appointment_date": "วันนัดครั้งถัดไป",
            "next_appointment_time": "เวลานัดครั้งถัดไป",
            "next_appointment_note": "หมายเหตุการนัดครั้งถัดไป",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # ฟิลด์ที่ "ไม่บังคับกรอก" (ให้เป็น optional)
        optional_fields = [
            "birth_province",
            "allergy_history",
            "father_name",
            "mother_name",

            "contact_village_no",
            "contact_soi",
            "contact_road",
            "phone_mobile_2",
            "phone_home",
            "phone_work",
            "email",

            "emergency_name",
            "emergency_relation",
            "emergency_phone1",
            "emergency_phone2",
            "emergency_phone_home",
            "emergency_phone_work",
            "emergency_email",
        ]

        for name in optional_fields:
            if name in self.fields:
                self.fields[name].required = False

        # ใส่ class bootstrap ให้ทุก field (พื้นฐาน)
        for name, field in self.fields.items():
            css = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (css + " form-control").strip()

        # field ที่ควรเป็น select ให้ใช้ class form-select แทน
        select_fields = [
            "title_th",
            "gender",
            "education_level",
            "marital_status",
            "blood_group",
            "contact_province",
            "contact_district",
            "contact_subdistrict",
            "status",
            
        ]
        for name in select_fields:
            if name in self.fields:
                self.fields[name].widget.attrs["class"] = "form-select"

        # textarea เล็กหน่อย
        if "allergy_history" in self.fields:
            self.fields["allergy_history"].widget.attrs.setdefault("rows", 2)

class TriageAssessmentForm(forms.ModelForm):
    class Meta:
        model = TriageAssessment
        fields = [
            "symptom_text",
            "pain_score",
            "fbs",
            "temp_c",
            "lab_k",
            "lab_mg",
            "lab_hct",
            "systolic_bp",
            "diastolic_bp",
            "has_dyspnea",
            "used_inhaler_but_not_better",
            "is_post_op",
            "post_op_days",
            "pregnant_ga_weeks",
            "has_abnormal_pregnant_symptom",
            "has_severe_psych_symptom",
            "tb_months_on_treatment",
        ]

        widgets = {
            "symptom_text": forms.Textarea(
                attrs={"rows": 3, "class": "form-control"}
            ),
            "pain_score": forms.NumberInput(
                attrs={"min": 0, "max": 10, "class": "form-control"}
            ),
            "fbs": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "เช่น 110"}
            ),
            "temp_c": forms.NumberInput(
                attrs={"step": "0.1", "class": "form-control", "placeholder": "เช่น 37.0"}
            ),
            "lab_k": forms.NumberInput(
                attrs={"step": "0.1", "class": "form-control", "placeholder": "ปกติ ~3.5–5.0"}
            ),
            "lab_mg": forms.NumberInput(
                attrs={"step": "0.1", "class": "form-control", "placeholder": "ปกติ ~1.8–2.5"}
            ),
            "lab_hct": forms.NumberInput(
                attrs={"step": "0.1", "class": "form-control"}
            ),
            "systolic_bp": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "ค่าบน เช่น 120"}
            ),
            "diastolic_bp": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "ค่าล่าง เช่น 80"}
            ),
            "post_op_days": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "เช่น 3"}
            ),
            "pregnant_ga_weeks": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "เช่น 30"}
            ),
            "tb_months_on_treatment": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "เช่น 1"}
            ),
        }

        help_texts = {
            "pain_score": "ให้ผู้ป่วยให้คะแนนความเจ็บปวด 0 = ไม่เจ็บเลย, 10 = เจ็บที่สุดที่เคยเป็น",
            "fbs": "ค่าน้ำตาลในเลือดตอนท้องว่าง หน่วย mg% (≥ 300 ถือว่าเสี่ยงสูง)",
            "temp_c": "อุณหภูมิร่างกาย หน่วยองศาเซลเซียส เช่น 37.0",
            "lab_k": "ค่าโพแทสเซียมในเลือด (ปกติประมาณ 3.5–5.0 meq; < 3.5 ถือว่าต่ำ)",
            "lab_mg": "ค่าแมกนีเซียมในเลือด (ปกติประมาณ 1.8–2.5; < 1.8 ถือว่าต่ำ)",
            "lab_hct": "ค่า Hematocrit บอกภาวะเลือดจาง (< 25 ถือว่าต่ำมาก)",
            "systolic_bp": "SBP = ค่าความดันตัวบน (เช่น 120 ใน 120/80)",
            "diastolic_bp": "DBP = ค่าความดันตัวล่าง (เช่น 80 ใน 120/80)",
            "pregnant_ga_weeks": "GA = อายุครรภ์เป็นสัปดาห์ (≥ 28 สัปดาห์ถือว่ามีความเสี่ยงสูง)",
            "tb_months_on_treatment": "ระยะเวลาที่รับยาวัณโรคต่อเนื่อง หน่วยเป็นเดือน",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # ใส่ class bootstrap ให้ checkbox/boolean ดูดีขึ้นนิดนึง
        bool_fields = [
            "has_dyspnea",
            "used_inhaler_but_not_better",
            "is_post_op",
            "has_abnormal_pregnant_symptom",
            "has_severe_psych_symptom",
        ]
        for name in bool_fields:
            if name in self.fields:
                self.fields[name].widget.attrs.setdefault("class", "form-check-input")


