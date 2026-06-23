from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Match
from .serializers import MatchSerializer
from django.http import JsonResponse
from django.shortcuts import render
import json
from django.views.decorators.csrf import csrf_exempt


@api_view(['POST'])
def add_match(request):
    print("DATA RECEIVED:", request.data)

    data = request.data

    team1 = data.get('team1')
    team2 = data.get('team2')
    score1 = data.get('team1_score')
    score2 = data.get('team2_score')

    # ✅ Validation
    if not team1 or not team2 or score1 is None or score2 is None:
        return Response({"error": "Invalid data"}, status=400)

    try:
        score1 = int(score1)
        score2 = int(score2)
    except:
        return Response({"error": "Score must be number"}, status=400)

    # 🏆 Winner logic
    if score1 > score2:
        winner = team1
    elif score2 > score1:
        winner = team2
    else:
        winner = "Draw"

    Match.objects.create(
        team1=team1,
        team2=team2,
        team1_score=score1,
        team2_score=score2,
        winner=winner
    )

    return Response({
        "message": "Match Added Successfully",
        "winner": winner
    })


@api_view(['GET'])
def get_matches(request):
    matches = Match.objects.all().order_by('-id')
    serializer = MatchSerializer(matches, many=True)
    return Response(serializer.data)


def top_score(request):
    match = Match.objects.order_by('-team1_score', '-team2_score').first()

    if match:
        data = {
            "team1": match.team1,
            "team2": match.team2,
            "team1_score": match.team1_score,
            "team2_score": match.team2_score,
            "winner": match.winner
        }
    else:
        data = {"message": "No data"}

    return JsonResponse(data)


# ✅ DELETE
@csrf_exempt
def delete_match(request, id):
    if request.method == "DELETE":
        try:
            match = Match.objects.get(id=id)
            match.delete()
            return JsonResponse({"message": "Deleted"})
        except:
            return JsonResponse({"error": "Not found"}, status=404)


# ✅ UPDATE
@csrf_exempt
def update_match(request, id):
    if request.method == "PUT":
        data = json.loads(request.body)

        try:
            match = Match.objects.get(id=id)

            match.team1 = data.get("team1")
            match.team2 = data.get("team2")
            match.team1_score = data.get("team1_score")
            match.team2_score = data.get("team2_score")

            # winner logic
            if match.team1_score > match.team2_score:
                match.winner = match.team1
            else:
                match.winner = match.team2

            match.save()

            return JsonResponse({"message": "Updated"})
        except:
            return JsonResponse({"error": "Not found"}, status=404)
        
@api_view(['GET'])
def search_match(request):
    query = request.GET.get('q')

    matches = Match.objects.filter(team1__icontains=query) | \
              Match.objects.filter(team2__icontains=query)

    serializer = MatchSerializer(matches, many=True)
    return Response(serializer.data)       

from django.shortcuts import render
from .models import Match

def home(request):
    matches = Match.objects.all()
    return render(request, 'index.html', {'matches': matches}) 

