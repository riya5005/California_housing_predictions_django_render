# predictions/views.py

from django.shortcuts import render
from rest_framework import viewsets, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend

from .models import HousePrediction
from .serializers import HousePredictionSerializer
from .ml_utils import predict_price
from .pagination import HousePredictionPagination


# HTML home page
def home(request):
    return render(request, 'predictions/index.html')


# ModelViewSet gives us all 5 operations automatically:
# GET    /api/predictions/         -> list()
# POST   /api/predictions/         -> create()
# GET    /api/predictions/<id>/    -> retrieve()
# PUT    /api/predictions/<id>/    -> update()
# PATCH  /api/predictions/<id>/    -> partial_update()
# DELETE /api/predictions/<id>/    -> destroy()

class HousePredictionViewSet(viewsets.ModelViewSet):
    queryset = HousePrediction.objects.all().order_by('-created_at')
    serializer_class = HousePredictionSerializer
    pagination_class = HousePredictionPagination

    # filtering, search, ordering
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['house_age']
    search_fields = ['med_inc', 'latitude', 'longitude']
    ordering_fields = ['predicted_price', 'created_at', 'med_inc']

    # POST /api/predictions/
    def create(self, request):
        serializer = HousePredictionSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            price = predict_price(
                data['med_inc'],
                data['house_age'],
                data['ave_rooms'],
                data['ave_bedrms'],
                data['population'],
                data['ave_occup'],
                data['latitude'],
                data['longitude']
            )
            obj = serializer.save(predicted_price=price)
            return Response({
                'id': obj.id,
                'predicted_price': obj.predicted_price,
                'message': 'Prediction created successfully'
            }, status=201)
        return Response(serializer.errors, status=400)

    # PUT /api/predictions/<id>/
    def update(self, request, pk=None):
        obj = self.get_object()
        serializer = HousePredictionSerializer(obj, data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            price = predict_price(
                data['med_inc'],
                data['house_age'],
                data['ave_rooms'],
                data['ave_bedrms'],
                data['population'],
                data['ave_occup'],
                data['latitude'],
                data['longitude']
            )
            obj = serializer.save(predicted_price=price)
            return Response({
                'id': obj.id,
                'predicted_price': obj.predicted_price,
                'message': 'Prediction updated successfully'
            })
        return Response(serializer.errors, status=400)

    # PATCH /api/predictions/<id>/   (send only fields you want to change)
    def partial_update(self, request, pk=None):
        obj = self.get_object()
        serializer = HousePredictionSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            data = serializer.validated_data
            price = predict_price(
                data.get('med_inc',    obj.med_inc),
                data.get('house_age',  obj.house_age),
                data.get('ave_rooms',  obj.ave_rooms),
                data.get('ave_bedrms', obj.ave_bedrms),
                data.get('population', obj.population),
                data.get('ave_occup',  obj.ave_occup),
                data.get('latitude',   obj.latitude),
                data.get('longitude',  obj.longitude)
            )
            obj = serializer.save(predicted_price=price)
            return Response({
                'id': obj.id,
                'predicted_price': obj.predicted_price,
                'message': 'Prediction partially updated'
            })
        return Response(serializer.errors, status=400)

    # Custom action: GET /api/predictions/expensive/?above=3.0
    @action(detail=False, methods=['get'])
    def expensive(self, request):
        threshold = float(request.query_params.get('above', 3.0))
        qs = HousePrediction.objects.filter(predicted_price__gte=threshold).order_by('-predicted_price')
        serializer = HousePredictionSerializer(qs, many=True)
        return Response({
            'count': qs.count(),
            'threshold': threshold,
            'results': serializer.data
        })