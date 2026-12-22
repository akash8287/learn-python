from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Student
from .serializers import StudentSerializer


class StudentAPI(APIView):

    def get(self, request):
        students = Student.objects.all()

        serializer = StudentSerializer(
            students, many=True
        )

        return Response(serializer.data)


    def post(self, request):
        serializer = StudentSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    def put(self, request, pk):
        student = Student.objects.get(id=pk)

        serializer = StudentSerializer(
            student,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)


    def delete(self, request, pk):
        student = Student.objects.get(id=pk)

        student.delete()

        return Response(
            {"message": "Student deleted successfully"}
        )