from django.db import models
from django.utils import timezone


class Patient(models.Model):
    TITLE_TH_CHOICES = [
        ("นาย", "นาย"),
        ("นาง", "นาง"),
        ("น.ส.", "น.ส."),
        ("ด.ช.", "ด.ช."),
        ("ด.ญ.", "ด.ญ."),
    ]

    GENDER_CHOICES = [
        ("M", "ชาย"),
        ("F", "หญิง"),
        ("O", "อื่น ๆ"),
    ]

    EDUCATION_CHOICES = [
        ("PRIMARY", "ประถมศึกษา"),
        ("SECONDARY", "มัธยมศึกษา"),
        ("VOC", "ปวช./ปวส."),
        ("BACHELOR", "ปริญญาตรี"),
        ("MASTER", "ปริญญาโท"),
        ("DOCTOR", "ปริญญาเอก"),
        ("OTHER", "อื่น ๆ"),
    ]

    MARITAL_CHOICES = [
        ("SINGLE", "โสด"),
        ("MARRIED", "สมรส"),
        ("DIVORCED", "หย่า"),
        ("WIDOWED", "หม้าย"),
        ("OTHER", "อื่น ๆ"),
    ]

    BLOOD_CHOICES = [
        ("A", "A"),
        ("B", "B"),
        ("AB", "AB"),
        ("O", "O"),
        ("UNK", "ไม่ทราบ"),
    ]

    STATUS_CHOICES = [
        ("STABLE", "ปกติ"),
        ("OBSERVE", "เฝ้าระวัง"),
        ("CRITICAL", "วิกฤต"),
    ]

    CARE_LEVEL_CHOICES = [
        ("LOW", "ไม่เร่งด่วน"),   # เขียว
        ("MEDIUM", "เฝ้าระวัง"),  # เหลือง
        ("HIGH", "เร่งด่วน"),     # แดง
    ]

    # ── สถานะอาการภาพรวม ─────────────────────────────
    status = models.CharField(
        "สถานะอาการ",
        max_length=10,
        choices=STATUS_CHOICES,
        default="STABLE",
    )

    triage_level = models.CharField(
        "ระดับความเร่งด่วน",
        max_length=10,
        choices=CARE_LEVEL_CHOICES,
        default="LOW",
    )

    # ── เลขประจำตัวผู้ป่วย ────────────────────────────
    patient_code = models.CharField(
        "เลขประจำตัวผู้ป่วย (HN)",
        max_length=20,
        unique=True,
        blank=True,
        null=True,
    )

    # ── ข้อมูลส่วนตัว (ภาษาไทย) ─────────────────────────
    citizen_id = models.CharField("เลขบัตรประชาชน", max_length=20, unique=True)
    title_th = models.CharField("คำนำหน้า", max_length=10, choices=TITLE_TH_CHOICES)
    first_name_th = models.CharField("ชื่อ", max_length=50)
    last_name_th = models.CharField("นามสกุล", max_length=50)

    # ข้อมูลชื่อภาษาอังกฤษ (ถ้ามี)
    title_en = models.CharField("คำนำหน้า (อังกฤษ)", max_length=20, blank=True)
    first_name_en = models.CharField("ชื่อ (อังกฤษ)", max_length=50, blank=True)
    last_name_en = models.CharField("นามสกุล (อังกฤษ)", max_length=50, blank=True)

    gender = models.CharField("เพศ", max_length=1, choices=GENDER_CHOICES)
    birth_date = models.DateField("วัน/เดือน/ปีเกิด")
    nationality = models.CharField("สัญชาติ", max_length=50)
    birth_country = models.CharField("ประเทศที่เกิด", max_length=50)
    birth_province = models.CharField("จังหวัดที่เกิด", max_length=50, blank=True)

    occupation = models.CharField("อาชีพ", max_length=100)
    religion = models.CharField("ศาสนา", max_length=50)
    education_level = models.CharField(
        "ระดับการศึกษาสูงสุด", max_length=20, choices=EDUCATION_CHOICES
    )
    marital_status = models.CharField(
        "สถานะภาพสมรส", max_length=20, choices=MARITAL_CHOICES
    )
    blood_group = models.CharField(
        "หมู่เลือด", max_length=3, choices=BLOOD_CHOICES
    )
    allergy_history = models.TextField(
        "ประวัติการแพ้ (ยา/อาหาร/อื่น ๆ)", blank=True
    )

    father_name = models.CharField("ชื่อ-นามสกุล บิดา", max_length=100, blank=True)
    mother_name = models.CharField("ชื่อ-นามสกุล มารดา", max_length=100, blank=True)

    # ── ข้อมูลทางคลินิกพื้นฐาน (ใช้คัดกรองอาการ) ─────────
    has_copd = models.BooleanField("มีประวัติ COPD", default=False)
    has_asthma = models.BooleanField("มีประวัติ Asthma", default=False)
    has_tb = models.BooleanField("เป็น/เคยเป็น วัณโรคปอด", default=False)
    has_hiv = models.BooleanField("ผู้ป่วย HIV", default=False)
    is_pregnant = models.BooleanField("ตั้งครรภ์", default=False)

    has_chronic_disease = models.BooleanField(
        "มีโรคเรื้อรังสำคัญ (DM/HT/CKD ฯลฯ)", default=False
    )
    is_immunocompromised = models.BooleanField(
        "ภูมิคุ้มกันต่ำ / ได้สเตียรอยด์ต่อเนื่อง", default=False
    )

    # ── ข้อมูลการติดต่อ ────────────────────────────────
    contact_house_no = models.CharField("บ้านเลขที่", max_length=50)
    contact_village_no = models.CharField("หมู่ที่", max_length=20, blank=True)
    contact_soi = models.CharField("ซอย", max_length=100, blank=True)
    contact_road = models.CharField("ถนน", max_length=100, blank=True)
    contact_province = models.CharField("จังหวัด", max_length=50)
    contact_district = models.CharField("อำเภอ/เขต", max_length=50)
    contact_subdistrict = models.CharField("ตำบล/แขวง", max_length=50)
    contact_postcode = models.CharField("รหัสไปรษณีย์", max_length=10)

    phone_mobile_1 = models.CharField("เบอร์โทรศัพท์มือถือ #1", max_length=20)
    phone_mobile_2 = models.CharField("เบอร์โทรศัพท์มือถือ #2", max_length=20, blank=True)
    phone_home = models.CharField("เบอร์โทรศัพท์บ้าน", max_length=20, blank=True)
    phone_work = models.CharField("เบอร์โทรที่ทำงาน", max_length=20, blank=True)
    email = models.EmailField("E-mail", blank=True)

    # ── ข้อมูลผู้ติดต่อกรณีฉุกเฉิน ─────────────────────
    emergency_name = models.CharField(
        "ชื่อ-นามสกุล ผู้ติดต่อได้ในกรณีฉุกเฉิน", max_length=100, blank=True
    )
    emergency_relation = models.CharField(
        "เกี่ยวข้องเป็น", max_length=50, blank=True
    )
    emergency_phone1 = models.CharField(
        "เบอร์โทรศัพท์มือถือ #1 (ฉุกเฉิน)", max_length=20, blank=True
    )
    emergency_phone2 = models.CharField(
        "เบอร์โทรศัพท์มือถือ #2 (ฉุกเฉิน)", max_length=20, blank=True
    )
    emergency_phone_home = models.CharField(
        "เบอร์โทรศัพท์บ้าน (ฉุกเฉิน)", max_length=20, blank=True
    )
    emergency_phone_work = models.CharField(
        "เบอร์โทรศัพท์ที่ทำงาน (ฉุกเฉิน)", max_length=20, blank=True
    )
    emergency_email = models.EmailField("E-mail ผู้ติดต่อฉุกเฉิน", blank=True)

    # ── ทีมดูแล & นัดถัดไป ──────────────────────────────
    primary_doctor = models.CharField(
        "แพทย์ประจำผู้ป่วย", max_length=100, blank=True
    )
    primary_nurse = models.CharField(
        "พยาบาลผู้รับผิดชอบ", max_length=100, blank=True
    )

    next_appointment_date = models.DateField(
        "วันนัดครั้งถัดไป", blank=True, null=True
    )
    next_appointment_time = models.TimeField(
        "เวลานัดครั้งถัดไป", blank=True, null=True
    )
    next_appointment_note = models.CharField(
        "หมายเหตุการนัดครั้งถัดไป", max_length=255, blank=True
    )

    # ------- logic สร้าง HN อัตโนมัติ -------
    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new and not self.patient_code:
            self.patient_code = f"HN{self.pk:06d}"
            Patient.objects.filter(pk=self.pk).update(patient_code=self.patient_code)

    def __str__(self):
        return f"{self.title_th}{self.first_name_th} {self.last_name_th}"

    @property
    def age(self):
        """คำนวณอายุจากวันเกิด (ปี)"""
        if not self.birth_date:
            return None
        today = timezone.now().date()
        return (
            today.year
            - self.birth_date.year
            - ((today.month, today.day) < (self.birth_date.month, self.birth_date.day))
        )


class TriageAssessment(models.Model):
    """
    บันทึกการประเมินอาการแต่ละครั้งของผู้ป่วย
    และใช้ logic คัดกรองตามเกณฑ์ (LOW / MEDIUM / HIGH)
    """

    DESTINATION_CHOICES = [
        ("ER", "ห้องฉุกเฉิน (ER)"),
        ("OPD_RED", "OPD เร่งด่วน (แดง)"),
        ("OPD_YELLOW", "OPD เฝ้าระวัง (เหลือง)"),
        ("OPD_GREEN", "OPD ปกติ (เขียว)"),
    ]

    destination = models.CharField(
        "ปลายทางการรักษา",
        max_length=20,
        choices=DESTINATION_CHOICES,
        default="OPD_GREEN",
    )

    SEVERITY_CHOICES = [
        ("LOW", "ไม่เร่งด่วน (เขียว)"),
        ("MEDIUM", "เฝ้าระวัง (เหลือง)"),
        ("HIGH", "เร่งด่วน (แดง)"),
    ]

    TRIAGE_QUEUE_CHOICES = [
        ("ER", "ER ฉุกเฉิน"),
        ("OPD_RED", "OPD เร่งด่วน (สีแดง)"),
        ("OPD_YELLOW", "OPD เร่งด่วน (สีเหลือง)"),
        ("OPD_NORMAL", "OPD ปกติ"),
    ]

    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE, related_name="triages"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    # ข้อความอาการที่คนไข้อธิบายเอง
    symptom_text = models.TextField("อาการที่ผู้ป่วยแจ้ง", blank=True)

    # อาการ/ตัวเลขที่ใช้คัดกรอง
    pain_score = models.IntegerField("Pain score (0-10)", blank=True, null=True)
    fbs = models.IntegerField("FBS (mg%)", blank=True, null=True)
    temp_c = models.FloatField("อุณหภูมิ (°C)", blank=True, null=True)

    lab_k = models.FloatField("K (meq)", blank=True, null=True)
    lab_mg = models.FloatField("Mg", blank=True, null=True)
    lab_hct = models.FloatField("Hct", blank=True, null=True)

    systolic_bp = models.IntegerField("SBP", blank=True, null=True)
    diastolic_bp = models.IntegerField("DBP", blank=True, null=True)

    has_dyspnea = models.BooleanField("หอบเหนื่อย", default=False)
    used_inhaler_but_not_better = models.BooleanField(
        "ใช้ยาพ่นแล้วไม่ดีขึ้น", default=False
    )

    is_post_op = models.BooleanField("อยู่ในช่วงหลังผ่าตัด", default=False)
    post_op_days = models.IntegerField("จำนวนวันหลังผ่าตัด", blank=True, null=True)

    pregnant_ga_weeks = models.IntegerField("GA (สัปดาห์)", blank=True, null=True)
    has_abnormal_pregnant_symptom = models.BooleanField(
        "มีอาการผิดปกติขณะตั้งครรภ์", default=False
    )

    has_severe_psych_symptom = models.BooleanField(
        "อาการทางจิตเวชรุนแรง/คุมตนเองไม่ได้", default=False
    )

    tb_months_on_treatment = models.IntegerField(
        "ระยะเวลารักษาวัณโรค (เดือน)", blank=True, null=True
    )

    severity = models.CharField(
        "ระดับความรุนแรง",
        max_length=10,
        choices=SEVERITY_CHOICES,
        default="LOW",
    )

    queue_type = models.CharField(
        "ประเภทคิว / ปลายทาง",
        max_length=20,
        choices=TRIAGE_QUEUE_CHOICES,
        default="OPD_NORMAL",
    )

    guideline_code = models.CharField(
        "เข้าเกณฑ์ข้อ", max_length=20, blank=True
    )

    def __str__(self):
        return f"Triage {self.patient} @ {self.created_at:%Y-%m-%d %H:%M}"

    # ----------------- LOGIC คัดกรอง -----------------
    def update_triage(self):
        """
        ประเมินทั้ง severity (LOW/MEDIUM/HIGH)
        และ queue_type (ER / OPD_RED / OPD_YELLOW / OPD_NORMAL)
        พร้อมกำหนด destination ให้ด้วย
        """
        p = self.patient
        age = p.age

        # --------- 1. กลุ่มฉุกเฉิน → ส่ง ER ---------
        if (
            self.systolic_bp is not None
            and self.diastolic_bp is not None
            and (self.systolic_bp >= 180 or self.diastolic_bp >= 110)
        ):
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.3.2"
            return

        if self.temp_c is not None and self.temp_c < 35.0:
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.5.1"
            return

        if self.fbs is not None and self.fbs >= 400:
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.6.5"
            return

        if self.pain_score is not None and self.pain_score >= 9:
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.6.7"
            return

        if (
            (self.lab_k is not None and self.lab_k <= 2.5)
            or (self.lab_k is not None and self.lab_k >= 6.5)
            or (self.lab_hct is not None and self.lab_hct <= 18)
        ):
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.6.8-1.6.9"
            return

        # --------- 2. คิวเร่งด่วนสีแดง → OPD_RED ---------
        if (p.has_copd or p.has_asthma) and self.has_dyspnea:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.1"
            return

        if self.pain_score is not None and self.pain_score >= 7:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.2"
            return

        if self.fbs is not None and 300 <= self.fbs < 400:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.3"
            return

        if (
            (self.lab_k is not None and self.lab_k < 3.5)
            or (self.lab_mg is not None and self.lab_mg < 1.8)
            or (self.lab_hct is not None and self.lab_hct < 25)
        ):
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.4"
            return

        if self.temp_c is not None and 39.0 <= self.temp_c <= 40.0:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.5"
            return

        if self.is_post_op and self.post_op_days is not None and self.post_op_days <= 7:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.x"
            return

        if p.is_pregnant and self.has_abnormal_pregnant_symptom:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.x"
            return

        if self.has_severe_psych_symptom:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.x"
            return

        # --------- 3. คิวเร่งด่วนสีเหลือง → OPD_YELLOW ---------
        if age is not None and age >= 80:
            self.severity = "MEDIUM"
            self.queue_type = "OPD_YELLOW"
            self.destination = "OPD_YELLOW"
            self.guideline_code = "2.2.2"
            return

        if age is not None and age < 5:
            self.severity = "MEDIUM"
            self.queue_type = "OPD_YELLOW"
            self.destination = "OPD_YELLOW"
            self.guideline_code = "2.2.3"
            return

        if (
            self.systolic_bp is not None
            and self.diastolic_bp is not None
            and (self.systolic_bp > 160 or self.diastolic_bp > 90)
        ):
            self.severity = "MEDIUM"
            self.queue_type = "OPD_YELLOW"
            self.destination = "OPD_YELLOW"
            self.guideline_code = "2.2.4"
            return

        if p.is_pregnant and self.pregnant_ga_weeks is not None:
            if self.pregnant_ga_weeks >= 28:
                self.severity = "MEDIUM"
                self.queue_type = "OPD_YELLOW"
                self.destination = "OPD_YELLOW"
                self.guideline_code = "2.2.5"
                return

        if p.has_tb and self.tb_months_on_treatment is not None:
            if self.tb_months_on_treatment < 2:
                self.severity = "MEDIUM"
                self.queue_type = "OPD_YELLOW"
                self.destination = "OPD_YELLOW"
                self.guideline_code = "2.2.7"
                return

        if p.is_immunocompromised:
            self.severity = "MEDIUM"
            self.queue_type = "OPD_YELLOW"
            self.destination = "OPD_YELLOW"
            self.guideline_code = "2.2.8"
            return

        # --------- 4. ถ้าไม่เข้าเกณฑ์อะไรเลย → OPD ปกติ ---------
        self.severity = "LOW"
        self.queue_type = "OPD_NORMAL"
        self.destination = "OPD_GREEN"
        self.guideline_code = ""

    def save(self, *args, **kwargs):
        # ประเมิน triage ก่อนเซฟ
        self.update_triage()
        super().save(*args, **kwargs)

        # อัปเดต triage_level และ status ของ patient ให้เป็นตามล่าสุด
        self.patient.triage_level = self.severity

        if self.severity == "HIGH":
            self.patient.status = "CRITICAL"
        elif self.severity == "MEDIUM":
            self.patient.status = "OBSERVE"
        else:
            self.patient.status = "STABLE"

        self.patient.save()


        # ----------------- LOGIC คัดกรอง -----------------
    def update_triage(self):
        """
        ประเมินทั้ง severity (LOW/MEDIUM/HIGH)
        และ queue_type (ER / OPD_RED / OPD_YELLOW / OPD_NORMAL)
        พร้อมกำหนด destination ให้ด้วย
        """
        p = self.patient
        age = p.age

        # --------- 1. กลุ่มฉุกเฉิน → ส่ง ER ---------

        # BP ≥ 180/110 (1.3.2)
        if (
            self.systolic_bp is not None
            and self.diastolic_bp is not None
            and (self.systolic_bp >= 180 or self.diastolic_bp >= 110)
        ):
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.3.2"
            return

        # ไข้ต่ำมาก < 35°C (1.5.1)
        if self.temp_c is not None and self.temp_c < 35.0:
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.5.1"
            return

        # FBS ≥ 400 mg% (สมมติเป็นฉุกเฉิน 1.6.5)
        if self.fbs is not None and self.fbs >= 400:
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.6.5"
            return

        # ปวดมาก PS ≥ 9
        if self.pain_score is not None and self.pain_score >= 9:
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.6.7"
            return

        # K <= 2.5 หรือ >= 6.5 หรือ Hct <= 18 (1.6.8–1.6.9)
        if (
            (self.lab_k is not None and self.lab_k <= 2.5)
            or (self.lab_k is not None and self.lab_k >= 6.5)
            or (self.lab_hct is not None and self.lab_hct <= 18)
        ):
            self.severity = "HIGH"
            self.queue_type = "ER"
            self.destination = "ER"
            self.guideline_code = "1.6.8-1.6.9"
            return

        # --------- 2. คิวเร่งด่วนสีแดง → OPD_RED ---------

        # COPD/Asthma หอบ (2.1.1)
        if (p.has_copd or p.has_asthma) and self.has_dyspnea:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.1"
            return

        # Pain 7–10 (2.1.2)
        if self.pain_score is not None and self.pain_score >= 7:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.2"
            return

        # FBS 300–399 (2.1.3)
        if self.fbs is not None and 300 <= self.fbs < 400:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.3"
            return

        # lab K<3.5, Mg<1.8, Hct<25 (2.1.4)
        if (
            (self.lab_k is not None and self.lab_k < 3.5)
            or (self.lab_mg is not None and self.lab_mg < 1.8)
            or (self.lab_hct is not None and self.lab_hct < 25)
        ):
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.4"
            return

        # ไข้ 39–40°C (2.1.5)
        if self.temp_c is not None and 39.0 <= self.temp_c <= 40.0:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.5"
            return

        # หลังผ่าตัด <= 7 วัน + มีอาการผิดปกติ
        if self.is_post_op and self.post_op_days is not None and self.post_op_days <= 7:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.x"
            return

        # ตั้งครรภ์ + มีอาการผิดปกติ
        if p.is_pregnant and self.has_abnormal_pregnant_symptom:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.x"
            return

        # จิตเวชรุนแรง
        if self.has_severe_psych_symptom:
            self.severity = "HIGH"
            self.queue_type = "OPD_RED"
            self.destination = "OPD_RED"
            self.guideline_code = "2.1.x"
            return

        # --------- 3. คิวเร่งด่วนสีเหลือง → OPD_YELLOW ---------

        # อายุ ≥ 80 ปี (2.2.2)
        if age is not None and age >= 80:
            self.severity = "MEDIUM"
            self.queue_type = "OPD_YELLOW"
            self.destination = "OPD_YELLOW"
            self.guideline_code = "2.2.2"
            return

        # เด็ก < 5 ปี (2.2.3)
        if age is not None and age < 5:
            self.severity = "MEDIUM"
            self.queue_type = "OPD_YELLOW"
            self.destination = "OPD_YELLOW"
            self.guideline_code = "2.2.3"
            return

        # BP > 160/90 (2.2.4)
        if (
            self.systolic_bp is not None
            and self.diastolic_bp is not None
            and (self.systolic_bp > 160 or self.diastolic_bp > 90)
        ):
            self.severity = "MEDIUM"
            self.queue_type = "OPD_YELLOW"
            self.destination = "OPD_YELLOW"
            self.guideline_code = "2.2.4"
            return

        # หญิงตั้งครรภ์ GA ≥ 28 สัปดาห์ (2.2.5)
        if p.is_pregnant and self.pregnant_ga_weeks is not None:
            if self.pregnant_ga_weeks >= 28:
                self.severity = "MEDIUM"
                self.queue_type = "OPD_YELLOW"
                self.destination = "OPD_YELLOW"
                self.guideline_code = "2.2.5"
                return

        # TB ช่วงกินยา < 2 เดือน (2.2.7)
        if p.has_tb and self.tb_months_on_treatment is not None:
            if self.tb_months_on_treatment < 2:
                self.severity = "MEDIUM"
                self.queue_type = "OPD_YELLOW"
                self.destination = "OPD_YELLOW"
                self.guideline_code = "2.2.7"
                return

        # ภูมิคุ้มกันต่ำ (2.2.8)
        if p.is_immunocompromised:
            self.severity = "MEDIUM"
            self.queue_type = "OPD_YELLOW"
            self.destination = "OPD_YELLOW"
            self.guideline_code = "2.2.8"
            return

        # --------- 4. ถ้าไม่เข้าเกณฑ์อะไรเลย → OPD ปกติ ---------
        self.severity = "LOW"
        self.queue_type = "OPD_NORMAL"
        self.destination = "OPD_GREEN"
        self.guideline_code = ""


    
