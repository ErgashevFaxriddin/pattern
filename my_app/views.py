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
    if page == 'computers':
        html = f"""
        <h1>{page}</h1>
        
        <p>
        A computer is a machine that can be programmed to automatically carry out sequences of arithmetic or logical operations (computation). Modern digital electronic computers can perform generic sets of operations known as programs, which enable computers to perform a wide range of tasks. The term computer system may refer to a nominally complete computer that includes the hardware, operating system, software, and peripheral equipment needed and used for full operation, or to a group of computers that are linked and function together, such as a computer network or computer cluster.
        </p>
        <a href="/"> << First page </a>
        """
    elif page == 'telephones':
        html = f"""
        <h1>{page}</h1>
        
        <p>
        "Phone" redirects here. For cell phones, see Mobile phone. For the handheld personal computer, see Smartphone. For other uses, see Phone (disambiguation) and Telephone (disambiguation).
        An old rotary dial telephone
        AT&T push button telephone made by Western Electric, model 2500 DMG black, 1980
        A telephone, commonly shortened to phone, is a telecommunications device that enables two or more users to conduct a conversation when they are too far apart to be easily heard directly. A telephone converts sound, typically and most efficiently the human voice, into electronic signals that are transmitted via cables and other communication channels to another telephone which reproduces the sound to the receiving user. The term is derived from Ancient Greek: τῆλε, romanized: tēle, lit. 'far' and φωνή (phōnē, voice), together meaning distant voice.[1]
        </p>    
        
        <a href="/"> << First page </a>
        """
    elif page == 'watches':
        html = f"""
        <h1>{page}</h1>
        
        <p>
        A watch is a timepiece carried or worn by a person. It is designed to maintain a consistent movement despite the motions caused by the person's activities. A wristwatch is worn around the wrist, attached by a watch strap or another type of bracelet, including metal bands or leather straps. A pocket watch is carried in a pocket, often attached to a chain. A stopwatch is a type of watch that measures intervals of time.
        </p>
        
        <a href="/"> << First page </a>
        """
    else:
        html = f"""
        <h1>Page {page}</h1>
        <h2>Unit {page}</h2>
        <a href="/"> << First page </a>
        """
    return HttpResponse(html)
