from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import MedicineForm

@login_required
def add_medicine(request):
    
    if request.method=='POST':
        form=MedicineForm(request.POST)

        if form.is_valid():
            medicine=form.save(commit=False)
            medicine.user=request.user
            medicine.save()

            return redirect('dashboard')

        else:
            print(form.errors)

    else:
        form=MedicineForm()
        
    return render(request,'medicines/add_medicine.html',{'form':form})


