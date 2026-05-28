from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AppointmentForm, ContactForm

def home(request):
    stats = [
        {'num': '25+', 'label': 'Specialist Doctors'},
        {'num': '15K+', 'label': 'Patients Served'},
        {'num': '12', 'label': 'Departments'},
        {'num': '98%', 'label': 'Satisfaction Rate'},
    ]
    departments = [
        {'icon': '❤️', 'name': 'Cardiology', 'desc': 'Heart health, ECG, stress tests & cardiac care.'},
        {'icon': '🧠', 'name': 'Neurology', 'desc': 'Brain, spine & nervous system disorders.'},
        {'icon': '👶', 'name': 'Pediatrics', 'desc': "Comprehensive care for children's health."},
        {'icon': '🦴', 'name': 'Orthopedics', 'desc': 'Bones, joints, sports injuries & surgery.'},
        {'icon': '🔬', 'name': 'Dermatology', 'desc': 'Skin conditions, cosmetic & laser treatments.'},
        {'icon': '👁️', 'name': 'Ophthalmology', 'desc': 'Eye exams, vision care & eye surgery.'},
    ]
    testimonials = [
        {'name': 'Michael R.', 'text': 'Dr. Patel and the cardiology team were exceptional. I felt heard and well cared for throughout my entire treatment.', 'dept': 'Cardiology'},
        {'name': 'Amara J.', 'text': 'Brought my daughter in for pediatric care. Dr. Moore was so gentle and thorough. The clinic is clean and modern.', 'dept': 'Pediatrics'},
        {'name': 'Thomas B.', 'text': 'After my knee surgery with Dr. Garcia, my recovery was smooth. The follow-up care was outstanding. Highly recommend.', 'dept': 'Orthopedics'},
    ]
    return render(request, 'clinic/home.html', {'stats': stats, 'departments': departments, 'testimonials': testimonials})

def services(request):
    departments = [
        {
            'icon': '❤️', 'name': 'Cardiology',
            'desc': 'Comprehensive heart care from diagnostics to intervention.',
            'services': ['ECG & Stress Testing', 'Echocardiography', 'Holter Monitoring', 'Cardiac Consultation', 'Blood Pressure Management', 'Heart Failure Treatment'],
            'doctor': 'Dr. Raj Patel, MD, FACC',
        },
        {
            'icon': '🧠', 'name': 'Neurology',
            'desc': 'Expert diagnosis and treatment of neurological conditions.',
            'services': ['EEG & EMG Testing', 'Migraine Management', 'Stroke Care', 'Epilepsy Treatment', 'Memory Disorders', 'Nerve Conduction Studies'],
            'doctor': 'Dr. Emeka Okafor, MD, PhD',
        },
        {
            'icon': '👶', 'name': 'Pediatrics',
            'desc': "From newborns to teens — your child's health is our priority.",
            'services': ['Routine Well-Child Visits', 'Vaccinations', 'Developmental Screening', 'Asthma & Allergy Care', 'Growth Monitoring', 'School Health Clearances'],
            'doctor': 'Dr. Lisa Moore, MD, FAAP',
        },
        {
            'icon': '🦴', 'name': 'Orthopedics',
            'desc': 'Advanced musculoskeletal care and sports medicine.',
            'services': ['Joint Replacement', 'Sports Injury Rehab', 'Fracture Care', 'Arthritis Treatment', 'Spine Disorders', 'Physical Therapy'],
            'doctor': 'Dr. Carlos Garcia, MD, FAAOS',
        },
        {
            'icon': '🔬', 'name': 'Dermatology',
            'desc': 'Medical and cosmetic skin care by certified dermatologists.',
            'services': ['Acne & Rosacea', 'Skin Cancer Screening', 'Eczema & Psoriasis', 'Laser Treatments', 'Botox & Fillers', 'Mole Removal'],
            'doctor': 'Dr. Jennifer Kim, MD, FAAD',
        },
        {
            'icon': '🩺', 'name': 'General Practice',
            'desc': 'Your first point of care for all health concerns.',
            'services': ['Annual Health Check-Ups', 'Chronic Disease Management', 'Preventive Care', 'Lab Testing & Bloodwork', 'Referrals to Specialists', 'Health Certificates'],
            'doctor': 'Dr. Sarah Ahmed, MD',
        },
    ]
    return render(request, 'clinic/services.html', {'departments': departments})

def booking(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Appointment request received! We'll confirm within 2 hours.")
            return redirect('booking_success')
    else:
        form = AppointmentForm()
    return render(request, 'clinic/booking.html', {'form': form})

def booking_success(request):
    return render(request, 'clinic/booking_success.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "📬 Message sent! We'll get back to you within 24 hours.")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'clinic/contact.html', {'form': form})
