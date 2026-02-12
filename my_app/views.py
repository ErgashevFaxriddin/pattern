from django.http import HttpResponse


def first_view(request):
    html = """

    <h1>Hello Django\nHow're you Django</h1>
    <h2>Main</h2>
    <a href="second/"> second page >> </a><br>
    <a href="pages/computers"> Computers page >> </a><br>
    <a href="pages/telephones"> telephones page >> </a><br>
    <a href="pages/watches"> watches page >> </a>

    """
    return HttpResponse(html)


def second_view(request):
    html = """

    <h1>Second</h1>
    <h2>second</h2>
    <a href="/"> << first page >> </a>

    """
    return HttpResponse(html)


def pages(request, page):
    html = f"""

    <h1>Page {page}</h1>
    <h2>Unit {page}</h2>
    <a href="/"> << First page </a>

    """
    return HttpResponse(html)
