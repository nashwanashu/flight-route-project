from django.shortcuts import render, redirect
from routes.forms import AirportRouteForm
from routes.models import Airport,Route

def mainhome(request):
    airports = Airport.objects.all() 
    return render(request, 'mainhome.html', {'airports': airports})


def add_airport(request):
    if request.method == 'POST':
        form = AirportRouteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_airport')  
    else:
        form = AirportRouteForm()

    return render(request, 'add_airport.html', {'form': form})



def find_node(start_airport, direction, n):
    current = start_airport
    for _ in range(n):
        children = current.children.filter(position=direction)
        if children.exists():
            current = children.first()  
        else:
            return None
    return current



def search_node(request):
    result = None
    airports = Airport.objects.all()

    if request.method == 'POST':
        airport_name = request.POST.get('airport')
        direction = request.POST.get('direction')
        n = int(request.POST.get('n', 1))

        try:
            start = Airport.objects.get(name=airport_name)
            node = find_node(start, direction, n)
            result = node.name if node else "No such node found"
        except Airport.DoesNotExist:
            result = "Airport not found"

    return render(request,'mainhome.html', {
        'airports': airports,
        'result': result,
    })


def route_find(request):
    airports = Airport.objects.all()
    context = {"airports": airports}

    if request.method == "POST":
        start_name = request.POST.get("start")
        action = request.POST.get("action")  

        try:
            start = Airport.objects.get(name=start_name)
        except Airport.DoesNotExist:
            context["error"] = "Invalid start airport."
            return render(request, "route_find.html", context)

        left_child = start.children.filter(position='L').first()
        right_child = start.children.filter(position='R').first()

        if not left_child or not right_child:
            context["error"] = "Both left and right paths must exist to compare."
            return render(request, "route_find.html", context)

        if action == "shortest":
            selected = left_child if left_child.duration < right_child.duration else right_child
            label = "Shortest Path"
        elif action == "longest":
            selected = left_child if left_child.duration > right_child.duration else right_child
            label = "Longest Path"
        else:
            context["error"] = "Invalid action."
            return render(request, "route_find.html", context)

        context.update({
            "selected_route": f"{start.name} → {selected.name}",
            "duration": selected.duration,
            "label": label
        })

    return render(request, "route_find.html", context)