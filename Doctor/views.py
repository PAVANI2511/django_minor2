from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt

# Template Views
def doctor_home(request):
    return render(request, 'doctor.html')

def doctor_details(request):
    return render(request, 'doctor_details.html')

def doctor_profile(request):
    return render(request, 'doctor_profile.html')

def doctor_contact(request):
    return render(request, 'doctor_contact.html')

# Dynamic URL Views
def doctor_id_detail(request, doctor_id):
    return HttpResponse(f"Doctor ID : {doctor_id}")

def doctor_name_detail(request, name):
    return HttpResponse(f"Doctor Name : {name}")

# API Views
def api_home(request):
    if request.method == 'GET':
        return JsonResponse({"message": "Welcome to Doctor API"})
    return JsonResponse({"error": "Method Not Allowed"}, status=405)

def api_details(request):
    if request.method == 'GET':
        return JsonResponse({
            "doctor_id": "D101",
            "doctor_name": "Dr. Ramesh Kumar",
            "specialization": "Cardiologist",
            "experience": "12 Years",
            "hospital": "City Hospital"
        })
    return JsonResponse({"error": "Method Not Allowed"}, status=405)

@csrf_exempt
def api_add(request):
    if request.method == 'POST':
        return JsonResponse({"message": "Doctor Added Successfully"})
    return JsonResponse({"error": "Method Not Allowed"}, status=405)

@csrf_exempt
def api_update(request):
    if request.method == 'PUT':
        return JsonResponse({"message": "Doctor Updated Successfully"})
    return JsonResponse({"error": "Method Not Allowed"}, status=405)

@csrf_exempt
def api_delete(request):
    if request.method == 'DELETE':
        return JsonResponse({"message": "Doctor Deleted Successfully"})
    return JsonResponse({"error": "Method Not Allowed"}, status=405)
