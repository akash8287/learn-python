import time


class MyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response


    def __call__(self, request):
        print("MyMiddleware")
        start_time = time.time()
        response = self.get_response(request)
        end_time = time.time()
        response["X-Response-Time"] = end_time - start_time
        print(f"Response time: {end_time - start_time} seconds")
        return response