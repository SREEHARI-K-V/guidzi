from django.forms import ValidationError
from django.shortcuts import render,redirect
from .import models
from . models import Agency, Job, JobApplication, OnlineClass, studentreg
from django.contrib import messages
import fitz  # PyMuPDF for PDF parsing
import spacy
import random

nlp = spacy.load("en_core_web_sm")

# Function to extract text from PDF
def extract_text_from_pdf(pdf_path):
    text = ""
    with fitz.open(pdf_path) as doc:
        for page in doc:
            text += page.get_text()
            print("extracted text: ", text)
    return text

def extract_entities(text):
    doc = nlp(text)
    skills = []
    for ent in doc.ents:
        # Filter for relevant entities, e.g., skills, qualifications
        if ent.label_ in ("ORG", "PERSON", "GPE", "NORP", "SKILL", "WORK_OF_ART", "MISC",
                          "DATE", "TIME", "MONEY", "QUANTITY", "PERCENT", "LANGUAGE", 
                          "PRODUCT", "EVENT", "FAC", "DEGREE",):
            skills.append(ent.text.lower())
    return set(skills)
# Create your views here.

def home(request):
    return render(request,'home.html')
def index(request):
    return render(request,'index.html')

def tindex(request):
    return render(request,'tindex.html')

def admin_panel(request):
    return render(request,'admin_panel.html')




def profile(request):
    e = request.session.get('email')  
    if not e:
        alert = "<script>alert('Need to Login');window.location.href='/student_login/';</script>"
        return HttpResponse(alert)

    else:
    
        if 'email' in request.session:
            email=request.session['email']
            try:
                user=models.studentreg.objects.get(email=email)
                user.password_suffix = user.password[-2:]  
            except :
                return redirect('studentreg')
    return render(request, 'profile.html', {'u':user})

def editprofile(request):
     if 'email' in request.session:
        email=request.session['email']
        user=models.studentreg.objects.get(email=email)
        
        if request.method=='POST':
            name=request.POST.get('name')
            regno=request.POST.get('register_no')
            address=request.POST.get('address')
            gender=request.POST.get('gender')
            course=request.POST.get('course')
            sem=request.POST.get('SEM')
            dob=request.POST.get('birth_date')
            phone=request.POST.get('phno')
            email=request.POST.get('email')
            password=request.POST.get('pass')
            profilepic=request.FILES.get('profilepic')
            user.name=name
            user.regno=regno
            user.add=address
            user.gender=gender
            user.course=course
            user.sem=sem
            user.dob=dob
            user.phno=phone
            user.password=password
            if profilepic:
                user.profilepic=profilepic
            user.save()
            return redirect('profile')
        else:
            
            return render (request,'editprofile.html',{'user':user})
        
        
def delprofile(request):
   if 'email' in request.session:
        email=request.session['email']
        user=models.studentreg.objects.get(email=email)
        user.delete()
        return redirect('index')
    
def logout(request):
    request.session.flush()
    
    return redirect('/')
    
    
# def teacherreg(request):
#     if request.method=='POST':
#         name=request.POST.get('name')
#         gender=request.POST.get('gender')
#         dep=request.POST.get('department')
#         course=request.POST.get('course')
#         phone=request.POST.get('phno')
#         email=request.POST.get('email')
#         password=request.POST.get('pass')
#         profilepic=request.FILES.get('profilepic')
#         try:
#             reg=models.teacherreg.objects.get(email=email)
#             if reg:
#                 msg='Email already exists!'
#                 return render(request,'teacherreg.html',{'msg':msg})
#         except :
#             obj=models.teacherreg(name=name,gender=gender,department=dep,course=course,phno=phone,email=email,password=password,profilepic=profilepic)
#             obj.save()
#             return redirect('tlogin')
        
        
#     return render(request,'teacherreg.html')

def tlogin(request):
    if request.method=='POST':
        email=request.POST.get('email')
        password=request.POST.get('pass')
        try:
            us=models.teacherreg.objects.get(email=email,password=password)
            semail=us.email
            request.session['email']=semail
            return redirect('tindex')
        except:
            msg="invalid username"
            return render(request,'tlogin.html',{'msg':msg})
    return render (request,'tlogin.html')

 
def tprofile(request):
    if 'email' in request.session:
        email=request.session['email']
        try:
            user=models.teacherreg.objects.get(email=email)
            user.password_suffix = user.password[-2:]  
        except :
            return redirect('teacherreg')
    return render(request, 'tprofile.html', {'u':user})

def tlogout(request):
     if 'email' in request.session:
        email=request.session['email']
        try:
            user=models.teacherreg.objects.get(email=email)
        except:
            return  redirect('tlogin') 
        request.session.flush()
        return redirect('home')
    
    
    
def teditprofile(request):
     if 'email' in request.session:
        email=request.session['email']
        user=models.teacherreg.objects.get(email=email)
        if request.method=='POST':
           name=request.POST.get('name')
           gender=request.POST.get('gender')
           department=request.POST.get('department')
           course=request.POST.get('course')
           phone=request.POST.get('phno')
           email=request.POST.get('email')
           password=request.POST.get('pass')
           profilepic=request.FILES.get('profilepic')
           user.name=name
           user.department=department
           user.gender=gender
           user.course=course
           user.phno=phone
           user.password=password
           if profilepic:
                user.profilepic=profilepic
           user.save()
           return redirect('tprofile')
        else:
            
            return render (request,'teditprofile.html',{'user':user})
        
        
def tdelprofile(request):
   if 'email' in request.session:
        email=request.session['email']
        user=models.teacherreg.objects.get(email=email)
        user.delete()
        return redirect('home')
  
  
#admin section start
  
# def adminlogin(request):
#     if request.method=='POST':
#         username=request.POST.get('username')
#         password=request.POST.get('pass')
#         try:
#             us=models.adminreg.objects.get(name=username,password=password)
#             username=us.name
#             request.session['username']=username
#             return redirect('adminindex')
#         except Exception as e:
#             print(e)
#             msg="invalid username"
#             return render(request,'adminlogin.html',{'msg':msg})
#     return render (request,'adminlogin.html') 


#admin staff details verification 
def adminstaffview(request):
    staff=teacherreg.objects.all()
    return render(request,'adminstaffview.html',{'staff': staff})

def update_verify_no(request, teacher_id):
    teacher = get_object_or_404(teacherreg, id=teacher_id)
    
    if request.method == 'POST':
        verify_no = request.POST.get('verify_no')
        teacher.verify_no = verify_no
        teacher.save()
        send_mail(
            'Verification Code Update',
            f'Your new verification code is: {verify_no}',
            'guidzi007@gmail.com',  # Replace with your sender email
            [teacher.email],     # Assumes teacherreg model has email field
            fail_silently=False,
        )
        alert="<script>alert('Verification code Created Successfully');window.location.href='/admin_panel/';</script>"
        return HttpResponse(alert)  # Redirect to the staff view after updating

    return HttpResponse("Invalid request", status=400)



def adprofile(request):
    if 'username' in request.session:
        username=request.session['username']
        try:
            user=models.studentreg.objects.all()
            return render(request, 'adprofile.html', {'u':user})
        except :
            return redirect('adminlogin')
    return redirect('adminlogin')
   
def editadprofile(request,sid):
    if 'username' in request.session:
        user=models.studentreg.objects.get(id=sid)
        if request.method=='POST':
            name=request.POST.get('name')
            regno=request.POST.get('register_no')
            address=request.POST.get('address')
            gender=request.POST.get('gender')
            course=request.POST.get('course')
            sem=request.POST.get('SEM')
            dob=request.POST.get('birth_date')
            phone=request.POST.get('phno')
            email=request.POST.get('email')
            password=request.POST.get('pass')
            profilepic=request.FILES.get('profilepic')
            user.name=name
            user.regno=regno
            user.add=address
            user.gender=gender
            user.course=course
            user.sem=sem
            user.dob=dob
            user.phno=phone
            user.password=password
            if profilepic:
                user.profilepic=profilepic
            user.save()
            return redirect('adprofile')
        else:
            user=models.studentreg.objects.get(id=sid)
            return render (request,'editadprofile.html',{'user':user})
    else:
        return redirect('adminlogin')
    
    
def deladprofile(request,sid):
   if 'username' in request.session:
        user=models.studentreg.objects.get(id=sid)
        user.delete()
        return redirect('adprofile')
    

def teacherlist(request):
    if 'username' in request.session:
        username=request.session['username']
        try:
            user=models.teacherreg.objects.all()
            return render(request, 'teacherlist.html', {'u':user})
        except :
            return redirect('adminlogin')
    return redirect('adminlogin')
   
def edittrprofile(request,tid):
     if 'username' in request.session:
        user=models.teacherreg.objects.get(id=tid)
        if request.method=='POST':
           name=request.POST.get('name')
           gender=request.POST.get('gender')
           department=request.POST.get('department')
           course=request.POST.get('course')
           phone=request.POST.get('phno')
           email=request.POST.get('email')
           password=request.POST.get('pass')
           profilepic=request.FILES.get('profilepic')
           user.name=name
           user.email=email
           user.department=department
           user.gender=gender
           user.course=course
           user.phno=phone
           user.password=password
           if profilepic:
                user.profilepic=profilepic
           user.save()
           return redirect('teacherlist')
       
        else:
            user=models.teacherreg.objects.get(id=tid)
            return render (request,'edittrprofile.html',{'user':user})
     else:   
        return redirect('teacherlist')
    
    
    
def deltrprofile(request,tid):
   if 'username' in request.session:
        user=models.teacherreg.objects.get(id=tid)
        user.delete()
        return redirect('teacherlist')
    
    

    
def addteacherreg(request):
    if request.method=='POST':
        name=request.POST.get('name')
        gender=request.POST.get('gender')
        dep=request.POST.get('department')
        course=request.POST.get('course')
        phone=request.POST.get('phno')
        email=request.POST.get('email')
        password=request.POST.get('pass')
        profilepic=request.FILES.get('profilepic')
        try:
            reg=models.teacherreg.objects.get(email=email)
            if reg:
                msg='Email already exists!'
                return render(request,'teacherreg.html',{'msg':msg})
        except :
            obj=models.teacherreg(name=name,gender=gender,department=dep,course=course,phno=phone,email=email,password=password,profilepic=profilepic)
            obj.save()
            return redirect('teacherlist')
        
        
    return render(request,'addteacherreg.html')


def addstudentreg(request):
    if request.method=='POST':
        name=request.POST.get('name')
        regno=request.POST.get('register_no')
        address=request.POST.get('address')
        gender=request.POST.get('gender')
        course=request.POST.get('course')
        sem=request.POST.get('SEM')
        dob=request.POST.get('birth_date')
        phone=request.POST.get('phno')
        email=request.POST.get('email')
        password=request.POST.get('pass')
        profilepic=request.FILES.get('profilepic')
        obj=models.studentreg(name=name,regno=regno,add=address,gender=gender,course=course,sem=sem,dob=dob,phno=phone,email=email,password=password,profilepic=profilepic)
        obj.save()
        return redirect('adprofile')
        
        
    return render(request,'addstudentreg.html')



def sfeedback(request):
    if 'email' in request.session:
        email=request.session['email']
        user=studentreg.objects.get(email=email)
        message = None
        if request.method == 'POST':
            feedback_text = request.POST.get('feedback')

        # Save the feedback to the database
            studentfeed.objects.create(student=user,feedback=feedback_text)

            message = "Thank you for your feedback!"

        return render(request, 'sfeedback.html', {'message': message})
    else:
        return redirect('index')
    
    

def feedback(request):
    if 'email' in request.session:
        email=request.session['email']
        user=teacherreg.objects.get(email=email)
        message = None
        if request.method == 'POST':
            feedback_text = request.POST.get('feedback')

        # Save the feedback to the database
            teacherfeed.objects.create(teacher=user,feedback=feedback_text)

            message = "Thank you for your feedback!"

        return render(request, 'feedback.html', {'message': message})
    else:
        return redirect('index')
    
    
# for agency
def feedbackagency(request):
    if 'email' in request.session:
        email=request.session['email']
        user=Agency.objects.get(email=email)
        message = None
        if request.method == 'POST':
            feedback_text = request.POST.get('feedback')

        # Save the feedback to the database
            agencyfeed.objects.create(agency=user,feedback=feedback_text)

            message = "Thank you for your feedback!"

        return render(request, 'feedback_agency.html', {'message': message})
    else:
        return redirect('/agency_login/')


def feedbacklist(request):
    if 'username' in request.session:
        username=request.session['username']
        try:
            user=models.teacherreg.objects.all()
            return render(request, 'teacherlist.html', {'u':user})
        except :
            return redirect('adminlogin')
    return redirect('adminlogin')



#Student Register
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import studentreg
from django.http import HttpResponse

def student_reg(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        regno = request.POST.get('regno')
        add = request.POST.get('add')
        gender = request.POST.get('gender')
        course = request.POST.get('course')
        sem = request.POST.get('sem')
        dob = request.POST.get('dob')
        phno = request.POST.get('phno')
        email = request.POST.get('email')
        password = request.POST.get('password')
        profilepic = request.FILES.get('profilepic')

        if studentreg.objects.filter(email=email).exists():
            alert_message = "<script>alert('This email is already existing ');window.location.href='/student_reg/';</script>"
            return HttpResponse(alert_message)

        student = studentreg(
            name=name, regno=regno, add=add, gender=gender,
            course=course, sem=sem, dob=dob, phno=phno,
            email=email, password=password, profilepic=profilepic
        )
        student.save()
        alert_message = "<script>alert('Your Registration is successfully completed ');window.location.href='/student_login/';</script>"
        return HttpResponse(alert_message)

    return render(request, 'student_reg.html')




def student_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            # Try to get the user from the database
            user = studentreg.objects.get(email=email, password=password)
            request.session['email'] = user.email
            alert_message = "<script>alert('Successfully logined ');window.location.href='/index/';</script>"
            return HttpResponse(alert_message)
            
        except studentreg.DoesNotExist:
            # If the user is not found or password is incorrect, return an error message
            msg = "Invalid email or password"
            return render(request, 'student_login.html', {'msg': msg})
    
    # Render the login page if the request method is not POST
    return render(request, 'student_login.html')


def student_profile(request):
    e = request.session.get('email')  
    
    if not e:
        alert = "<script>alert('Need to Login');window.location.href='/student_login/';</script>"
        return HttpResponse(alert)
    else:
        email=request.session['email']
        cr = studentreg.objects.get(email=email)
        if cr:
            user_info = {
                'name':cr.name,
                'email':cr.email,
                'profilepic':cr.profilepic,
                'course':cr.course,
                'sem':cr.sem
                
                
            }
            return render(request,'student_profile.html',user_info)
        else:
            return render(request,'student_profile.html')
    
# def student_update(request):
#     email=request.session['email']
#     cr = studentreg.objects.get(email=email)
    
#     if cr:
#         user_info = {
#             'name':cr.name,
#             'regno':cr.regno,
#             'add':cr.add,
#             'gender':cr.gender,
#             'course':cr.course,
#             'sem':cr.sem,
#             'dob':cr.dob,
#             'phno':cr.phno,
#             'email':cr.email,
#             'password':cr.password,
#             'profilepic':cr.profilepic,
            
            
#         }
#         return render(request,'student_update.html',user_info)
#     else:
#         return render(request,'student_update.html')

from django.shortcuts import render, redirect
from .models import studentreg

def student_update(request):
    
        # Get the current student's data based on their email
    email = request.session['email']
    cr = studentreg.objects.get(email=email)
     # Redirect if the student does not exist

    if request.method == 'POST':
        # Save the updated information from the form
        cr.name = request.POST.get('name')
        cr.regno = request.POST.get('regno')
        cr.add = request.POST.get('address')
        cr.gender = request.POST.get('gender')
        cr.course = request.POST.get('course')
        cr.sem = request.POST.get('sem')
        cr.dob = request.POST.get('dob')
        cr.phno = request.POST.get('phno')

        # Update the password only if it's provided
        password = request.POST.get('password')
        if password:
            cr.password = password

        # Handle profile picture upload
        profilepic = request.FILES.get('profilepic')
        if profilepic:
            cr.profilepic = profilepic

        cr.save()  # Save the updated information to the database
        return redirect('student_profile')  # Redirect to the profile page after saving

    # If the request is a GET request, show the current student data
    user_info = {
        'name': cr.name,
        'regno': cr.regno,
        'add': cr.add,
        'gender': cr.gender,
        'course': cr.course,
        'sem': cr.sem,
        'dob': cr.dob,
        'phno': cr.phno,
        'email': cr.email,
        'password': cr.password,  # Password is displayed as a pre-filled field
        'profilepic': cr.profilepic,
    }

    return render(request, 'student_update.html', user_info)

    
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render
from .models import studentreg
from django.contrib import messages

def student_forget_password(request):
    if request.method=="POST":
        email=request.POST.get('email')
        
        try:
            user = studentreg.objects.get(email=email)
            password = user.password  # Retrieve the password (you may want to handle this differently in practice)

            # Send the password to the user via email
            subject = 'Your Password Reset Request'
            message = f'Hello {user.name},\n\nYour password is: {password}\n\nIf you did not request this, please reset your password.'
            from_email = settings.DEFAULT_FROM_EMAIL  # You need to configure this in your settings

            # Send the email
            send_mail(subject, message, from_email, [email])

            # Display a success message
            messages.success(request, "An email with your password has been sent.")

        except studentreg.DoesNotExist:
            # Handle the case where the email doesn't exist in the database
            messages.error(request, "Email address not found. Please try again.")
        
    return render(request, 'studentforget.html')

def teacher_forget_password(request):
    if request.method=="POST":
        email=request.POST.get('email')
        
        try:
            user = teacherreg.objects.get(email=email)
            password = user.password  # Retrieve the password (you may want to handle this differently in practice)

            # Send the password to the user via email
            subject = 'Your Password Reset Request'
            message = f'Hello {user.name},\n\nYour password is: {password}\n\nIf you did not request this, please reset your password.'
            from_email = settings.DEFAULT_FROM_EMAIL  # You need to configure this in your settings

            # Send the email
            send_mail(subject, message, from_email, [email])

            # Display a success message
            messages.success(request, "An email with your password has been sent.")

        except teacherreg.DoesNotExist:
            # Handle the case where the email doesn't exist in the database
            messages.error(request, "Email address not found. Please try again.")
        
    return render(request, 'teacherforgot.html')


def agency_forget_password(request):
    if request.method=="POST":
        email=request.POST.get('email')
        
        try:
            user = Agency.objects.get(email=email)
            password = user.password  # Retrieve the password (you may want to handle this differently in practice)

            # Send the password to the user via email
            subject = 'Your Password Reset Request'
            message = f'Hello {user.full_name},\n\nYour password is: {password}\n\nIf you did not request this, please reset your password.'
            from_email = settings.DEFAULT_FROM_EMAIL  # You need to configure this in your settings

            # Send the email
            send_mail(subject, message, from_email, [email])

            # Display a success message
            messages.success(request, "An email with your password has been sent.")

        except Agency.DoesNotExist:
            # Handle the case where the email doesn't exist in the database
            messages.error(request, "Email address not found. Please try again.")
        
    return render(request, 'agencyforgot.html')


from django.utils import timezone

def proupdate(request):
    
    email = request.session.get('email')

    if not email:
        return redirect('student_login')  

    if request.method == "POST":
        user = teacherreg.objects.get(email=email)
        
        
        name = request.POST.get('name')
        regno = request.POST.get('regno')
        add = request.POST.get('add')
        gender = request.POST.get('gender')
        course = request.POST.get('course')
        sem = request.POST.get('sem')
        dob = request.POST.get('dob')
        phno = request.POST.get('phno')
        email = request.POST.get('email')
        password = request.POST.get('password')
        profilepic = request.FILES.get('profilepic') 

       
        user.name = name
        user.regno = regno
        user.add = add
        user.gender = gender
        user.course = course
        user.sem = sem
        user.dob = dob
        user.phno=phno
        user.email = email
        user.password = password
                
        
        if profilepic:
            user.profilepic = profilepic
        

        
        user.save()
        
        
        user_info = {
            'name':user.name,
            'regno':user.regno,
            'add':user.add,
            'gender':user.gender,
            'course':user.course,
            'sem':user.sem,
            'dob':user.dob,
            'phno':user.phno,
            'email':user.email,
            'password':user.password,
            'profilepic':user.profilepic,
            
            
        }
        
        return render(request, 'index.html', user_info)
    else:
        
        user = studentreg.objects.get(email=email)
       
        return render(request, 'student_update.html', {
            'name':user.name,
            'regno':user.regno,
            'add':user.add,
            'gender':user.gender,
            'course':user.course,
            'sem':user.sem,
            'dob':user.dob,
            'phno':user.phno,
            'email':user.email,
            'password':user.password,
            'profilepic':user.profilepic, 
        })
    
#teacher registration
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import teacherreg

def teacher_reg(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        gender = request.POST.get('gender')
        department = request.POST.get('department')
        course = request.POST.get('course')
        phno = request.POST.get('phno')
        email = request.POST.get('email')
        password = request.POST.get('password')
        profilepic = request.FILES.get('profilepic')

        # Check if the email is already registered
        if teacherreg.objects.filter(email=email).exists():
            alert_message = "<script>alert('Email is already existing ');window.location.href='/teacher_reg/';</script>"
            return HttpResponse(alert_message)

        # Create and save the teacher object
        teacher = teacherreg(
            name=name,
            gender=gender,
            department=department,
          
            phno=phno,
            email=email,
            password=password,
            profilepic=profilepic
        )
        teacher.save()

        alert_message = "<script>alert('Your registration is successfully completed! ');window.location.href='/teacher_login/';</script>"
        return HttpResponse(alert_message)
    
    return render(request, 'teacher_reg.html')


def teacher_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        verify=request.POST.get('verification')
        
        try:
            # Try to get the user from the database
            user = teacherreg.objects.get(email=email, password=password, verify_no=verify)
            request.session['email'] = user.email
            alert_message = "<script>alert('Successfully logined ');window.location.href='/tindex/';</script>"
            return HttpResponse(alert_message)
            
        except teacherreg.DoesNotExist:
            # If the user is not found or password is incorrect, return an error message
            msg = "Invalid email or password or verification code "
            return render(request, 'teacher_login.html', {'msg': msg})
    
    # Render the login page if the request method is not POST
    return render(request, 'teacher_login.html')


def teacher_profile(request):
    email=request.session['email']
    cr = teacherreg.objects.get(email=email)
    if cr:
        user_info = {
            'name':cr.name,
            'email':cr.email,
            'profilepic':cr.profilepic,
            
            'department':cr.department
            
            
        }
        return render(request,'teacher_profile.html',user_info)
    else:
        return render(request,'teacher_profile.html')
    
def teacher_update(request):
    email=request.session['email']
    cr = teacherreg.objects.get(email=email)
    if cr:
        user_info = {
            'name':cr.name,
            'gender':cr.gender,
            'department':cr.department,
            'phno':cr.phno,
            'email':cr.email,
            'password':cr.password,
            'profilepic':cr.profilepic,
            
            
        }
        return render(request,'teacher_update.html',user_info)
    else:
        return render(request,'teacher_update.html')



from django.utils import timezone

def teacher_proupdate(request):
    
    email = request.session.get('email')

    if not email:
        return redirect('teacher_login')  

    if request.method == "POST":
        user = teacherreg.objects.get(email=email)
        
        
        name = request.POST.get('name')
        gender = request.POST.get('gender')
        department = request.POST.get('department')
       
        phno = request.POST.get('phno')
        email = request.POST.get('email')
        password = request.POST.get('password')
        profilepic = request.FILES.get('profilepic') 

       
        user.name = name
        user.department= department
        user.gender = gender
       
        
        user.phno=phno
        user.email = email
        user.password = password
                
        
        if profilepic:
            user.profilepic = profilepic
        

        
        user.save()
        
        
        user_info = {
            'name':user.name,
            'department':user.department,
            'gender':user.gender,
           
            'phno':user.phno,
            'email':user.email,
            'password':user.password,
            'profilepic':user.profilepic,
            
            
        }
        
        alert_message = "<script>alert('Your updations are successfully completed! ');window.location.href='/tindex/';</script>"
        return HttpResponse(alert_message)
    else:
        
        user = teacherreg.objects.get(email=email)
       
        return render(request, 'teacher_update.html', {
            'name':user.name,
            'department':user.department,
            'gender':user.gender,
            
            
            'phno':user.phno,
            'email':user.email,
            'password':user.password,
            'profilepic':user.profilepic, 
        })
    

#admin login
def admin_login(request):
   if request.method=="POST":
      uname=request.POST.get('username')
      psword=request.POST.get('password')
      u='admin'
      p='admin'
      if uname==u:
         if psword==p:
            alert_message = "<script>alert('Login Successfully ');window.location.href='/admin_panel/';</script>"
            return HttpResponse(alert_message)
            
   return render(request,'admin_login.html')

from django.shortcuts import render, get_object_or_404, redirect
from .models import teacherreg

def teacher_list(request):
    """View to list all teachers."""
    teachers = teacherreg.objects.all().order_by('-id')
    return render(request, 'teacher_list.html', {'teachers': teachers})

def delete_teacher(request, id):
    """View to delete a teacher by ID."""
    teacher = get_object_or_404(teacherreg, id=id)
    teacher.delete()
    alert_message = "<script>alert('Deleted Successfully ');window.location.href='/teachers/';</script>"
    return HttpResponse(alert_message)


from django.shortcuts import render, get_object_or_404, redirect
from .models import studentreg

def student_list(request):
    """View to list all students."""
    students = studentreg.objects.all().order_by('-id')
    return render(request, 'student_list.html', {'students': students})

def delete_student(request, id):
    """View to delete a student by ID."""
    student = get_object_or_404(studentreg, id=id)
    student.delete()
    alert_message = "<script>alert('Deleted Successfully ');window.location.href='/students/';</script>"
    return HttpResponse(alert_message)





from .models import Note
from django.http import HttpResponse

def note_form(request):
    email = request.session.get('email')
    if not email:
        return redirect('teacher_login')  # Redirect to login if no email in session

    try:
        teacher = teacherreg.objects.get(email=email)
    except teacherreg.DoesNotExist:
        return redirect('tindex')
    
    if request.method == 'POST':
        # Retrieve data from the request
        title = request.POST.get('title')
        content = request.POST.get('content')
        file = request.FILES.get('file')

        if title and content:
            # Create a new note
            note = Note.objects.create(
                title=title,
                content=content,
                teacher=teacher,
                file=file
            )
            note.save()

            alert_message = "<script>alert('Notes uploaded successfully  ');window.location.href='/tindex/';</script>"
            return HttpResponse(alert_message)
        else:
            return HttpResponse("Title and content are required.", status=400)

    return render(request, 'note_form.html')



def online_class_form(request):
    email = request.session.get('email')
    if not email:
        return redirect('teacher_login')  # Redirect to login if no email in session

    try:
        teacher = teacherreg.objects.get(email=email)
    except teacherreg.DoesNotExist:
        return redirect('tindex')
    if request.method == 'POST':
        
        title = request.POST.get('title')
        description = request.POST.get('description')
        video_file = request.FILES.get('video_file')
        links = request.POST.get('links')

        if title and description:
            # Create a new online class
            online_class = OnlineClass.objects.create(
                title=title,
                description=description,
                teacher=teacher,
                video_file=video_file,
                links=links
            )
            online_class.save()

            alert_message = "<script>alert('Upload Video classes successfully ');window.location.href='/tindex/';</script>"
            return HttpResponse(alert_message)
        else:
            return HttpResponse("Title and description are required.", status=400)

    return render(request, 'online_class_form.html')

def notes_list(request):
    notes = Note.objects.all().order_by('-id') # Fetch all notes
    return render(request, 'notes_list.html', {'notes': notes})

def note_delete(request, note_id):
    
    note = get_object_or_404(Note, id=note_id)
    note.delete()
    alert_message = "<script>alert('Deleted Successfully ');window.location.href='/admin_panel/';</script>"
    return HttpResponse(alert_message)

# def note_delete(request, note_id):
#     note = Note.objects.get(id=note_id)
#     if request.method == 'POST':
#         note.delete()  # Delete the note
#         alert_message = "<script>alert('Deleted Successfully! ');window.location.href='/admin_panel/';</script>"
#         return HttpResponse(alert_message)
#     return render(request, 'notes_list.html', {'note': note})

def online_class_list(request):
    classes = OnlineClass.objects.all()
    return render(request, 'online_class_list.html', {'classes': classes})

def online_class_list_student(request):
    # classes = OnlineClass.objects.all()
    
    user_email = request.session.get('email')  # Get student email from session
    
    if not user_email:
        messages.error(request, "You must be logged in to view notes.")
        return redirect('login')  

    try:
        student = studentreg.objects.get(email=user_email)  # Get the student based on session email
        student_course = student.course  # Get student's course
        classes = OnlineClass.objects.filter(teacher__department=student_course)  
    except studentreg.DoesNotExist:
        classes = OnlineClass.objects.none()  # No notes if student is not found
    return render(request, 'online_class_list_student.html', {'classes': classes})

def notes_list_students(request):
    user_email = request.session.get('email')  # Get student email from session
    
    if not user_email:
        messages.error(request, "You must be logged in to view notes.")
        return redirect('login')  

    try:
        student = studentreg.objects.get(email=user_email)  # Get the student based on session email
        student_course = student.course  # Get student's course
        notes = Note.objects.filter(teacher__department=student_course).order_by('-created_at')  
    except studentreg.DoesNotExist:
        notes = Note.objects.none()  # No notes if student is not found

    return render(request, 'studentnotesview.html', {'notes': notes})



def online_class_delete(request, pk):
    
    online_class = get_object_or_404(OnlineClass, id=pk)
    online_class.delete()
    alert_message = "<script>alert('Deleted Successfully ');window.location.href='/admin_panel/';</script>"
    return HttpResponse(alert_message)

def agency_list(request):
    agencies = Agency.objects.all().order_by('-id') # Retrieve all agencies
    return render(request, 'agency_list.html', {'agencies': agencies})

def delete_agency(request, agency_id):
    agency = get_object_or_404(Agency, id=agency_id)
    agency.delete()
    alert_message = "<script>alert('Deleted Successfully'); window.location.href='/agency_list/';</script>"
    return HttpResponse(alert_message)


from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.core.exceptions import ValidationError
from django.utils.dateparse import parse_date
from datetime import date
import re
def agency_reg(request):
    if request.method == "POST":
        # Extract data from the POST request
        full_name = request.POST.get('full_name')
        email = request.POST.get('email').lower()  # Normalize email
        password = request.POST.get('password')
        birth_date = request.POST.get('birth_date')
        address = request.POST.get('address')
        proof = request.POST.get('proof')
        phone_number = request.POST.get('phone_number')
        gender = request.POST.get('gender')
        profile_pic = request.FILES.get('profile_pic')  # Handle file upload

        # Basic validation for required fields
        if not full_name or not email or not password or not birth_date:
            messages.error(request, "Full name, email, password, and birth date are required fields.")
            return render(request, 'agency_reg.html')

        # Validate email uniqueness
        if Agency.objects.filter(email=email).exists():
            alert_message = "<script>alert('This email is already registered. Please choose a different email.');window.location.href='/agency_reg/';</script>"
            return HttpResponse(alert_message)
           
        # Validate phone number
        if not re.match(r'^\d{10}$', phone_number):
            messages.error(request, "Please enter a valid 10-digit phone number.")
            return render(request, 'agency_reg.html')

        # Validate birth date
        birth_date_parsed = parse_date(birth_date)
        if not birth_date_parsed:
            messages.error(request, "Please enter a valid birth date.")
            return render(request, 'agency_reg.html')

        today = date.today()
        age = today.year - birth_date_parsed.year - ((today.month, today.day) < (birth_date_parsed.month, birth_date_parsed.day))
        if age < 18:
            messages.error(request, "You must be at least 18 years old to register.")
            return render(request, 'agency_reg.html')

        if birth_date_parsed > today:
            messages.error(request, "Birth date cannot be in the future.")
            return render(request, 'agency_reg.html')

        # Create and save the agency object
        try:
            agency = Agency(
                full_name=full_name,
                email=email,
                password=password,
                birth_date=birth_date,
                address=address,
                proof=proof,
                phone_number=phone_number,
                gender=gender,
                profile_pic=profile_pic  # Store the uploaded file
            )
            agency.save()
            alert_message = "<script>alert('Agency registered successfully.');window.location.href='/agency_login/';</script>"
            return HttpResponse(alert_message)
            
        except ValidationError as e:
            messages.error(request, f"Error: {e.message}")
            return render(request, 'agency_reg.html')

    return render(request, 'agency_reg.html')

def agency_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            # Try to find the user based on the email and password
            us = Agency.objects.get(email=email, password=password)
            
            # Store the email in the session
            request.session['email'] = us.email
            alert_message = "<script>alert('Login success ');window.location.href='/agency_home/';</script>"
            return HttpResponse(alert_message)
            
        except Agency.DoesNotExist:
            # If no matching user is found, set error message
            mm = "Invalid email or password"
            return render(request, 'agency_login.html', {'mm': mm})
    
    # If the request is a GET request, just render the login page
    return render(request, 'agency_login.html')

def agency_home(request):
    return render(request, 'agency_home.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import Agency

def agency_profile(request):
    # Fetching the user from the session
    email = request.session.get('email')
    
    if email:
        try:
            # Fetch the user profile
            cr = Agency.objects.get(email=email)
        except Agency.DoesNotExist:
            cr = None
        
        # If the profile exists, process the update logic
        if cr:
            if request.method == 'POST':
                # Capture data from form, but ensure sensitive data like email and password are handled correctly
                full_name = request.POST.get('full_name', cr.full_name)
                email = request.POST.get('email', cr.email)  # Keep the email the same as it's readonly
                password = request.POST.get('password', cr.password)
                birth_date = request.POST.get('birth_date', cr.birth_date)
                address = request.POST.get('address', cr.address)
                proof = request.POST.get('proof', cr.proof)
                phone_number = request.POST.get('phone_number', cr.phone_number)
                gender = request.POST.get('gender', cr.gender)

                # Only update password if a new one is provided
                if password and password != cr.password:
                    cr.password = password  # Hash the password before saving

                # Update the other fields
                cr.full_name = full_name
                cr.email = email  # Email remains unchanged
                cr.birth_date = birth_date
                cr.address = address
                cr.proof = proof
                cr.phone_number = phone_number
                cr.gender = gender
                
                # Handle profile pic upload
                profile_pic = request.FILES.get('profile_pic')
                if profile_pic:
                    cr.profile_pic = profile_pic

                # Save the updated profile
                cr.save()
                alert_message = "<script>alert('Profile updated successfully! ');window.location.href='/agency_profile/';</script>"
                return HttpResponse(alert_message)
                
            # If not POST, render the profile page with current user data
            user_info = {
                'full_name': cr.full_name,
                'email': cr.email,
                'password': cr.password,  # Consider not sending password here for security
                'birth_date': cr.birth_date,
                'address': cr.address,
                'proof': cr.proof,
                'phone_number': cr.phone_number,
                'gender': cr.gender,
                'profile_pic': cr.profile_pic,
            }
            return render(request, 'agency_profile.html', user_info)
        else:
            # If user doesn't exist, you can redirect or handle the case as needed
            messages.error(request, 'User profile not found.')
            return redirect('agency_home')  # Adjust to your home or login page
    else:
        # If session email doesn't exist, redirect or return appropriate message
        messages.error(request, 'Please login first.')
        return redirect('agency_login')  # Adjust if necessary


def post_job(request):
    email = request.session.get('email')
    if not email:
        return redirect('agency_login')  # Redirect to login if no email in session

    try:
        agency = Agency.objects.get(email=email)
    except Agency.DoesNotExist:
        return redirect('agency_home')  # Redirect if donor not found

    if request.method == 'POST':
        # Retrieve donation amount from form data
        title = request.POST.get('title')
        description = request.POST.get('description')
        location = request.POST.get('location')
        required_skills = request.POST.get('required_skills')
        contact_phone = request.POST.get('contact_phone')
        file = request.FILES.get('file')
        
        Job.objects.create(
            agency=agency,
            title=title,
            description=description,
            location=location,
            required_skills=required_skills,
            contact_phone=contact_phone,
            file=file
        )
        alert_message = "<script>alert('Post Job  success ');window.location.href='/agency_home/';</script>"
        return HttpResponse(alert_message)
    # If GET request, render the form with donor details
    user_info = {
        'full_name': agency.full_name,
        'email': agency.email,
        'phone_number': agency.phone_number,
        'address': agency.address,
    }
    return render(request, 'post_job.html', user_info)

def jobs(request):
    jobs = Job.objects.all()  # Assuming you have a Job model
    return render(request, 'jobs.html', {'jobs': jobs})

def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)
    
    if request.method == 'POST':
        try:
            # Assuming the logged-in user's email corresponds to a worker's email
            email = request.session.get('email')
            student = studentreg.objects.get(email=email)
            
            # Check if the student has already applied for this job
            existing_application = JobApplication.objects.filter(job=job, student=student).exists()
            
            if existing_application:
                # Return an alert if the user has already applied
                return HttpResponse("<script>alert('You have already applied for this job.'); window.location.href='/index/';</script>", content_type="text/html")

            # Save the job application with the uploaded resume
            application = JobApplication(
                job=job,
                student=student,
                message=request.POST.get('message'),  # Optional message from user
                file=request.FILES.get('resume')  # Uploaded resume
            )
            application.save()
            
            alert_message = "<script>alert('Your application was successfully submitted!'); window.location.href='/index/';</script>"
            return HttpResponse(alert_message, content_type="text/html")
        
        except studentreg.DoesNotExist:
            return HttpResponse("You must be registered as a worker to apply for jobs.", status=400)
    
    return render(request, 'apply_job.html', {'job': job})


def jobapplicationlist(request):
    email = request.session.get('email')
    if email:
        # Find the agency based on the logged-in user's email
        agency = Agency.objects.filter(email=email).first()
        
        if agency:
            # Filter applications for jobs posted by this agency
            applications = JobApplication.objects.filter(job__agency=agency)
        else:
            applications = JobApplication.objects.none()  # No applications if agency is not found

        return render(request, 'jobapplicationlist.html', {'applications': applications})
    else:
        return redirect('agency_login')

# def update_job_application_status(request, application_id):
#     application = get_object_or_404(JobApplication, id=application_id)
    
#     if request.method == 'POST':
#         new_status = request.POST.get('status')
        
#         if new_status in dict(JobApplication.STATUS_CHOICES):
#             application.status = new_status
#             application.save()
#             messages.success(request, f"Status updated to {application.get_status_display()}")
#         else:
#             messages.error(request, "Invalid status.")
        
#         return redirect('jobapplicationlist')  # Redirect back to the list view
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import JobApplication

def update_job_application_status(request, application_id):
    application = get_object_or_404(JobApplication, id=application_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        
        if new_status in dict(JobApplication.STATUS_CHOICES):
            application.status = new_status
            application.save()
            messages.success(request, f"Status updated to {application.get_status_display()}")

            # Send email if status is 'accepted'
            if new_status == 'accepted':
                subject = f"Congratulations! Your Application for {application.job.title} Has Been Approved"
                message = (
                    f"Dear {application.student.name},\n\n"
                    f"We are thrilled to inform you that your application for the job '{application.job.title}' "
                    f"has been accepted. Please contact us for the next steps.\n\n"
                    f"Best regards,\n"
                    f"The Job Portal Team"
                )
                from_email = settings.DEFAULT_FROM_EMAIL
                recipient_list = [application.student.email]

                try:
                    send_mail(
                        subject,
                        message,
                        from_email,
                        recipient_list,
                        fail_silently=False,
                    )
                    messages.info(request, "Approval email sent to the student.")
                except Exception as e:
                    messages.error(request, f"Failed to send email: {str(e)}")
        else:
            messages.error(request, "Invalid status.")
        
        return redirect('jobapplicationlist')
    
  
    return render(request, 'update_application.html', {'application': application})

# from .models import Quiz
# import openai

# # Set your OpenAI API key
# openai.api_key = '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'

# def generate_question(request):
#     if request.method == "POST":
#         topic = request.POST.get("topic", "general knowledge")
#         prompt = f"Please generate exactly 10 multiple-choice questions that are directly related to the topic '{topic}'.Each question should have 4 options (A, B, C, D), with one correct answer. After each question, indicate the correct answer in this format:'Correct answer: <option>'.Important: Do not generate more than 10 questions. If you generate more than 10, only provide the first 10 questions. Each question must relate specifically to {topic}. Separate each question with a blank line."
#         try:
#             response = openai.ChatCompletion.create(
#                 model="gpt-3.5-turbo",
#                 messages=[
#                     {"role": "system", "content": "You are a helpful assistant."},
#                     {"role": "user", "content": prompt},
#                 ],
#                 max_tokens=1000,
#             )
#             content = response["choices"][0]["message"]["content"].strip()
#             questions = content.split("\n\n")  # Separate questions by blank lines
            
#             for q in questions:
#                 lines = q.split("\n")
#                 question = lines[0].strip()
#                 options = [line.split(") ", 1)[-1].strip() for line in lines[1:5]]
#                 correct_option_text = next((line for line in lines if "Correct answer:" in line), None)
#                 correct_letter = correct_option_text.split(":")[-1].strip().upper()
#                 correct_option = {"A": 1, "B": 2, "C": 3, "D": 4}.get(correct_letter)

#                 if correct_option is None:
#                     continue  # Skip invalid questions

#                 Quiz.objects.create(
#                     question=question,
#                     option1=options[0],
#                     option2=options[1],
#                     option3=options[2],
#                     option4=options[3],
#                     correct_option=correct_option,
#                 )
#             return redirect("take_quiz")  # Redirect to the quiz page after saving
#         except Exception as e:
#             return render(request, "generate_question.html", {"error": str(e)})
#     return render(request, "generate_question.html")
# def take_quiz(request):
#     quizzes = Quiz.objects.all()
#     if request.method == "POST":
#         score = 0
#         total_questions = quizzes.count()
#         for quiz in quizzes:
#             selected = request.POST.get(f"q{quiz.id}")
#             if selected and int(selected) == quiz.correct_option:
#                 score += 1
#         rating = "Excellent" if score > total_questions * 0.8 else "Good" if score > total_questions * 0.5 else "Needs Improvement"
        
#         # Render results before deleting
#         result_response = render(request, "result.html", {
#             "score": score,
#             "total": total_questions,
#             "rating": rating
#         })
        
#         # Delete all quiz questions after calculating results
#         Quiz.objects.all().delete()
        
#         return result_response
    
#     return render(request, "take_quiz.html", {"quizzes": quizzes})

from .models import Quiz
import openai

# Set your OpenAI API key
openai.api_key = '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'

def generate_question(request):
    if request.method == "POST":
        topic = request.POST.get("topic", "general knowledge")
        prompt = f"Please generate exactly 10 multiple-choice questions that are directly related to the topic '{topic}'. Each question should have 4 options (A, B, C, D), with one correct answer. After each question, indicate the correct answer in this format: 'Correct answer: <option>'. Important: Do not generate more than 10 questions. If you generate more than 10, only provide the first 10 questions. Each question must relate specifically to {topic}. Separate each question with a blank line."
        
        try:
            # Clear existing questions in the Quiz model
            Quiz.objects.all().delete()

            # Generate new questions using OpenAI API
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": prompt},
                ],
                max_tokens=1000,
            )
            content = response["choices"][0]["message"]["content"].strip()
            questions = content.split("\n\n")[:11]  # Ensure only the first 10 questions are taken
            
            # Process and save exactly 10 questions
            for q in questions:
                lines = q.split("\n")
                if len(lines) < 6:  # Ensure question has question text, 4 options, and correct answer
                    continue
                
                question = lines[0].strip()
                options = [line.split(") ", 1)[-1].strip() for line in lines[1:5]]
                correct_option_text = next((line for line in lines if "Correct answer:" in line), None)
                
                if not correct_option_text:
                    continue  # Skip if no correct answer is provided
                
                correct_letter = correct_option_text.split(":")[-1].strip().upper()
                correct_option = {"A": 1, "B": 2, "C": 3, "D": 4}.get(correct_letter)

                if correct_option is None:
                    continue  # Skip invalid questions

                # Save the question to the Quiz model
                Quiz.objects.create(
                    question=question,
                    option1=options[0],
                    option2=options[1],
                    option3=options[2],
                    option4=options[3],
                    correct_option=correct_option,
                )
            
            # Redirect to the quiz page after saving exactly 10 questions
            return redirect("take_quiz")
        
        except Exception as e:
            return render(request, "generate_question.html", {"error": str(e)})
    
    return render(request, "generate_question.html")

def take_quiz(request):
    quizzes = Quiz.objects.all()
    if request.method == "POST":
        score = 0
        total_questions = quizzes.count()
        for quiz in quizzes:
            selected = request.POST.get(f"q{quiz.id}")
            if selected and int(selected) == quiz.correct_option:
                score += 1
        rating = "Excellent" if score > total_questions * 0.8 else "Good" if score > total_questions * 0.5 else "Needs Improvement"
        
        # Render results before deleting
        result_response = render(request, "result.html", {
            "score": score,
            "total": total_questions,
            "rating": rating
        })
        
        # Delete all quiz questions after calculating results
        Quiz.objects.all().delete()
        
        return result_response
    
    return render(request, "take_quiz.html", {"quizzes": quizzes})

# def take_quiz(request):
#     quizzes = Quiz.objects.all()
#     if request.method == "POST":
#         score = 0
#         total_questions = quizzes.count()
#         for quiz in quizzes:
#             selected = request.POST.get(f"q{quiz.id}")
#             if selected and int(selected) == quiz.correct_option:
#                 score += 1
#         rating = "Excellent" if score > total_questions * 0.8 else "Good" if score > total_questions * 0.5 else "Needs Improvement"
#         return render(request, "result.html", {"score": score, "total": total_questions, "rating": rating})
#     return render(request, "take_quiz.html", {"quizzes": quizzes})

#chatbot

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import openai
import json

openai.api_key = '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'

def chatbot(request):
    # Set initial question for the interview
    first_question = "Tell me about yourself. What motivates you to pursue this role?"
    return render(request, 'chatbot.html', {'first_question': first_question})

@csrf_exempt
def process_question(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_response = data.get('response', '').strip()

            # If no response is provided, ask the question again
            if not user_response:
                return JsonResponse({
                    'status': 'error',
                    'message': 'Please provide a response.'
                })
            
            # AI processing: Analyze the user's response and generate feedback
            prompt = (
                f"The user answered: {user_response}. "
                "Analyze this response for an interview. Identify mistakes, suggest improvements.Provide it short in 30 word and concise next question."
            )
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[ 
                    {"role": "system", "content": (
                        "You are an interview coach. Ask questions, analyze responses, "
                        "identify mistakes, and provide constructive feedback to help the user succeed in interviews."
                    )},
                    {"role": "user", "content": prompt}
                ]
            )

            bot_response = response['choices'][0]['message']['content'].strip()

            return JsonResponse({
                'status': 'success',
                'response_message': bot_response,
            })
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
        
from .models import*   
def resume(request):
    if 'email' in request.session:  
        email = request.session['email']
        user = studentreg.objects.get(email=email)  
        resumedtls, created = Resumes.objects.get_or_create(jobseeker=user)
        if request.method == 'POST':
            resum = request.FILES.get('resume')
            if resum:
                resumedtls.resume_file = resum  
            resumedtls.save() 
            return redirect('findjob')
        return render(request, 'resumeupload.html')
    return render(request, 'resumeupload.html')

import requests
import urllib.parse
from groq import Groq  

client = Groq(api_key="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")

RAPIDAPI_KEY = "5659871bb9msh0c1d0cf56ee7423p198b9ajsnac7cd20ccaa4"
RAPIDAPI_HOST = "youtube138.p.rapidapi.com"

def findJob(request):
    if 'email' not in request.session:
        return redirect('student_login')

    email = request.session['email']
    user = studentreg.objects.get(email=email)
    
    try:
        resumedtls = Resumes.objects.get(jobseeker=user)
    except Resumes.DoesNotExist:
        alert = "<script>alert('No resume found! Please complete your profile.');window.location.href='/jobseekprofile/';</script>"
        return HttpResponse(alert)
    
    jobs = Job.objects.all()
    resume_path = resumedtls.resume_file.path
    resume_text = extract_text_from_pdf(resume_path)
    resume_entities = extract_entities(resume_text)  

    # ✅ Keep only relevant skills
    relevant_skills = {
        "python", "java", "javascript", "c++", "html", "css", "ruby", "sql", "react", 
        "node.js", "angular", "vue.js", "swift", "go", "docker", "kubernetes", "aws", 
        "azure", "photoshop", "illustrator", "design", "ux/ui", "machine learning", 
        "data science", "deep learning", "artificial intelligence", "flutter", "django", "tensorflow"
    }

    resume_skills = {skill.lower() for skill in resume_entities if skill.lower() in relevant_skills}

    matched_jobs = []

    for job in jobs:
        job_keywords = set(job.title.lower().split()) | set(job.required_skills.lower().split())
        matched_keywords = resume_skills.intersection(job_keywords)
        match_score = len(matched_keywords) / len(job_keywords) if job_keywords else 0

        if match_score > 0:
            matched_jobs.append({
                "job": job,
                "score": match_score,
                "matched_keywords": matched_keywords
            })

    matched_jobs.sort(key=lambda x: x["score"], reverse=True)

    # ✅ Fetch 1-2 relevant tutorial videos using RapidAPI YouTube API
    recommended_videos = []
    
    for skill in list(resume_skills)[:2]:  # Get max 2 videos
        try:
            url = "https://youtube138.p.rapidapi.com/search/"
            querystring = {"q": f"{skill} tutorial", "hl": "en", "gl": "US"}
            headers = {
                "x-rapidapi-key": RAPIDAPI_KEY,
                "x-rapidapi-host": RAPIDAPI_HOST
            }
            
            response = requests.get(url, headers=headers, params=querystring)
            data = response.json()
            
            if "contents" in data:
                for item in data["contents"]:
                    if "video" in item:
                        video_id = item["video"]["videoId"]
                        video_url = f"https://www.youtube.com/embed/{video_id}"
                        
                        recommended_videos.append({
                            "video_url": video_url,
                            "description": f"Watch this tutorial to improve your {skill} skills."
                        })
                        break  # Only add one video per skill
        
        except Exception as e:
            print(f"Error fetching video for {skill}: {e}")

    return render(request, 'findjobs.html', {
        'matched_jobs': matched_jobs,
        'recommended_videos': recommended_videos
    })


from django.shortcuts import render, redirect
from .models import Profile
import requests

# API function to generate dynamic descriptions
from groq import Groq

client = Groq(
    api_key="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"
)

def fetch_description(query):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": query}]
        )
        if response and response.choices:
            return response.choices[0].message.content.strip()
        return "Failed to fetch description."
    except Exception as e:
        return f"Error: {str(e)}"

# # Example usage
# print(fetch_description("What is quantum computing?"))


# Main view to handle form submission and resume rendering
from django.shortcuts import render, redirect
from .models import Profile


def profile_view(request):
    if request.method == "POST":
        job_date_from = request.POST.get('job_date_from', '')
        job_date_to = request.POST.get('job_date_to', '')

        # If the date fields are empty strings, set them to None
        if not job_date_from:
            job_date_from = None
        if not job_date_to:
            job_date_to = None          
        profile = Profile(
            name=request.POST.get('name', ''),
            skills=",".join(request.POST.getlist('skills')),  # Join multiple skills into a string
            title=request.POST.get('title', ''),
            address=request.POST.get('address', ''),
            email=request.POST.get('email', ''),
            social=request.POST.get('social', ''),
            number=request.POST.get('number', ''),
            objective=request.POST.get('objective', ''),
            company_name=request.POST.get('company_name', ''),
            job_title=request.POST.get('job_title', ''),
            job_works=request.POST.get('job_works', ''),
            job_date_from=job_date_from,
            job_date_to=job_date_to,
            college_name=request.POST.get('college_name', ''),
            course=request.POST.get('course', ''),
            course_modules=request.POST.get('course_modules', ''),
            gpa=request.POST.get('gpa', ''),
            profile_picture=request.FILES.get('profile_picture'),
        )

        # Generate concise descriptions using updated minimalist prompts
        profile.profile_description = fetch_description(
            f"Write a brief professional summary for {profile.name}, a {profile.title} skilled in {profile.skills}, in 50 words or less."
        )
        profile.job_description = fetch_description(
            f"Write a short job description for the role of {profile.job_title} at {profile.company_name}, highlighting {profile.job_works} in 50 words or less."
        )

        profile.save()

        return redirect("resume", profile_id=profile.id)

    resumes = Profile.objects.all()
    return render(request, "resumeform.html", {"resumes": resumes})



def resume_view(request, profile_id):
    profile = Profile.objects.get(id=profile_id)
    return render(request, "resume.html", {"profile": profile})

def deleteresume(request,id):
    profile = Profile.objects.get(id=id)
    profile.delete()
    return redirect("generateresume")

def agency_jobs_view(request):
    jobs = Job.objects.filter(agency__email=request.session.get('email'))
    return render(request, 'agencyjobs.html', {'jobs': jobs})

def deletejob(request,id):
    job = Job.objects.get(id=id)
    job.delete()
    return redirect('agency_jobs')
