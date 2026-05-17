from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import School, Major


def index(request):
    schools = School.objects.all()

    return render(request, 'index.html', {
        'schools': schools
    })
def school_majors(request, id):
    school = get_object_or_404(School, id=id)
    return render(request, 'majors.html',
                  {'school': school,
                            'majors': school.majors.all()})

def map(request):
    return render(request, 'map.html')

def kalkulator_bodova(request):
    result = None
    majors = []
    if request.method == 'POST':
        g6 = float(request.POST.get('grade6') or 0)
        g7 = float(request.POST.get('grade7') or 0)
        g8 = float(request.POST.get('grade8') or 0)
        sr = float(request.POST.get('serbian') or 0)
        mt = float(request.POST.get('math') or 0)
        el = float(request.POST.get('elective') or 0)
        result = 4 * (g6 + g7 + g8) + 0.7 * (sr + mt) + el * 0.6
        for major in Major.objects.all():
            if major.points_last_year is None:
                majors.append(major)
                continue
            if result >= major.points_last_year:
                majors.append(major)
    return render(request, 'kalkulator_bodova.html',
        {"result": result,
                "majors": majors})