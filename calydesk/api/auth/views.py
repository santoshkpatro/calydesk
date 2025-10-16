from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import status


class AuthViewSet(ViewSet):

    @action(detail=False, methods=["get"])
    def status(self, request, *args, **kwargs):
        return Response({"status": "ok"}, status=status.HTTP_200_OK)
