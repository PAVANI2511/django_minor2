from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt

# Template Views
def patient_home(request):
    return render(request, 'patient.html')

def patient_details(request):
    return render(request, 'patient_details.html')

def patient_report(request):
    return render(request, 'patient_report.html')

def patient_bill(request):
    return render(request, 'patient_bill.html')

# Dynamic URL Views
def patient_id_detail(request, patient_id):
    return HttpResponse(f"Patient ID : {patient_id}")

def patient_name_detail(request, name):
    return HttpResponse(f"Patient Name : {name}")

# API Views
def api_home(request):
    if request.method == 'GET':
        return JsonResponse({"message": "Welcome to Patient API"})
    return JsonResponse({"error": "Method Not Allowed"}, status=405)

def api_details(request):
    if request.method == 'GET':
        return JsonResponse({
            "patient_id": "P201",
            "patient_name": "Rahul Sharma",
            "age": 28,
            "gender": "Male",
            "disease": "Viral Fever"
        })
    return JsonResponse({"error": "Method Not Allowed"}, status=405)

@csrf_exempt
def api_add(request):
    if request.method == 'POST':
        return JsonResponse({"message": "Patient Added Successfully"})
    return JsonResponse({"error": "Method Not Allowed"}, status=405)

@csrf_exempt
def api_update(request):
    if request.method == 'PUT':
        return JsonResponse({"message": "Patient Updated Successfully"})
    return JsonResponse({"error": "Method Not Allowed"}, status=405)

@csrf_exempt
def api_delete(request):
    if request.method == 'DELETE':
        return JsonResponse({"message": "Patient Deleted Successfully"})
    return JsonResponse({"error": "Method Not Allowed"}, status=405)
