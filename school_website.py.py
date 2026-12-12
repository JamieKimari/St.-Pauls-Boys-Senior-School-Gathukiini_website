import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os


# ============================================================
# ST PAUL'S BOYS' SENIOR SCHOOL, GATHUKI-INI
# SCHOOL WEBSITE
# ============================================================


# ============================================================
# MAIN WINDOW
# ============================================================

root = tk.Tk()

root.title(
    "St Paul's Boys' Senior School, Gathuki-ini"
)

root.geometry(
    "1200x800"
)

root.minsize(
    1000,
    700
)

root.configure(
    bg="#f4f7fb"
)


# ============================================================
# PROGRAM FOLDER
# ============================================================

program_folder = os.path.dirname(
    os.path.abspath(__file__)
)


# ============================================================
# COLORS
# ============================================================

BLUE = "#174a7e"
DARK_BLUE = "#0e3559"
LIGHT_BLUE = "#d9eaf7"
BACKGROUND = "#f4f7fb"
WHITE = "#ffffff"
TEXT = "#333333"
GREEN = "#238636"
GOLD = "#d89b20"
MAROON = "#800000"
RED = "#B22222"
GOLD ="#FFD700"
Lightpink="#FFB6C1"
# ============================================================
# EASY IMAGE SETTINGS
# ============================================================
#
# CHANGE THESE TWO NUMBERS IF YOU WANT TO MAKE
# THE SLIDESHOW BIGGER OR SMALLER.
#
# Example:
#
# SLIDE_WIDTH = 1200
# SLIDE_HEIGHT = 450
#
# ============================================================

SLIDE_WIDTH = 1100
SLIDE_HEIGHT = 400


# ============================================================
# LOGO SETTINGS
# ============================================================
#
# Change these if your logo needs to be smaller/larger.
#
# ============================================================

LOGO_WIDTH = 150
LOGO_HEIGHT = 150


# ============================================================
# IMAGE FILE TYPES
# ============================================================

image_extensions = (
    ".jpg",
    ".jpeg",
    ".png",
    ".gif"
)


# ============================================================
# FIND SCHOOL LOGO
# ============================================================

logo_path = os.path.join(
    program_folder,
    "school_logo.png"
)

logo = None


# ============================================================
# LOAD SCHOOL LOGO
# ============================================================

try:

    if not os.path.exists(logo_path):

        print(
            "WARNING: school_logo.png was not found."
        )

        print(
            "Expected location:",
            logo_path
        )

    else:

        logo_image = Image.open(
            logo_path
        )

        print(
            "Original logo size:",
            logo_image.size
        )

        # Make a copy so we do not accidentally modify
        # the original image.
        logo_image = logo_image.copy()

        # Resize logo while keeping its proportions.
        logo_image.thumbnail(
            (
                LOGO_WIDTH,
                LOGO_HEIGHT
            ),
            Image.Resampling.LANCZOS
        )

        print(
            "New logo size:",
            logo_image.size
        )

        logo = ImageTk.PhotoImage(
            logo_image
        )

        print(
            "School logo loaded successfully!"
        )

except Exception as error:

    print(
        "School logo could not be loaded."
    )

    print(
        "Error:",
        error
    )
# ============================================================
# FIND SLIDESHOW FOLDER
# ============================================================

slideshow_folder = os.path.join(
    program_folder,
    "slideshow"
)


# ============================================================
# FIND SLIDESHOW IMAGES
# ============================================================

slideshow_files = []


if os.path.exists(
    slideshow_folder
):

    for filename in os.listdir(
        slideshow_folder
    ):

        lower_name = filename.lower()

        if lower_name.endswith(
            image_extensions
        ):

            slideshow_files.append(
                filename
            )

else:

    print(
        "WARNING: slideshow folder was not found."
    )

    print(
        "Expected location:",
        slideshow_folder
    )


slideshow_files.sort()


# ============================================================
# SHOW FOUND IMAGES
# ============================================================

print()
print(
    "======================================"
)

print(
    "SLIDESHOW IMAGES FOUND"
)

print(
    "======================================"
)


for filename in slideshow_files:

    print(
        filename
    )


print(
    "======================================"
)


# ============================================================
# LOAD SLIDESHOW IMAGES
# ============================================================

slideshow_images = []


for filename in slideshow_files:

    try:

        image_path = os.path.join(
            slideshow_folder,
            filename
        )

        image = Image.open(
            image_path
        )

        # ----------------------------------------------------
        # Convert image to RGB
        # ----------------------------------------------------

        if image.mode not in (
            "RGB",
            "RGBA"
        ):

            image = image.convert(
                "RGB"
            )


        # ----------------------------------------------------
        # ORIGINAL SIZE
        # ----------------------------------------------------

        original_width = image.width
        original_height = image.height


        # ----------------------------------------------------
        # CALCULATE SCALE
        #
        # The larger ratio is used so that the photograph
        # completely fills the slideshow.
        # ----------------------------------------------------

        width_ratio = (
            SLIDE_WIDTH /
            original_width
        )

        height_ratio = (
            SLIDE_HEIGHT /
            original_height
        )

        scale = max(
            width_ratio,
            height_ratio
        )


        # ----------------------------------------------------
        # CALCULATE NEW SIZE
        # ----------------------------------------------------

        new_width = int(
            original_width * scale
        )

        new_height = int(
            original_height * scale
        )


        # ----------------------------------------------------
        # RESIZE
        # ----------------------------------------------------

        image = image.resize(

            (
                new_width,
                new_height
            ),

            Image.Resampling.LANCZOS
        )


        # ----------------------------------------------------
        # CROP TO EXACT SLIDESHOW SIZE
        # ----------------------------------------------------

        left = (
            new_width -
            SLIDE_WIDTH
        ) // 2

        top = (
            new_height -
            SLIDE_HEIGHT
        ) // 2

        right = (
            left +
            SLIDE_WIDTH
        )

        bottom = (
            top +
            SLIDE_HEIGHT
        )


        image = image.crop(

            (
                left,
                top,
                right,
                bottom
            )
        )


        # ----------------------------------------------------
        # CONVERT TO TKINTER IMAGE
        # ----------------------------------------------------

        photo = ImageTk.PhotoImage(
            image
        )


        slideshow_images.append(
            photo
        )


        print(
            "Loaded slideshow image:",
            filename
        )


    except Exception as error:

        print(
            "Could not load:",
            filename
        )

        print(
            "Error:",
            error
        )


# ============================================================
# CURRENT SLIDE
# ============================================================

current_slide = 0


# ============================================================
# HEADER
# ============================================================

header = tk.Frame(

    root,

    bg=BLUE,

    height=155
)

header.pack(
    fill="x"
)

header.pack_propagate(
    False
)


# ============================================================
# LOGO AREA
# ============================================================

logo_frame = tk.Frame(

    header,

    bg=BLUE,

    width=150,

    height=150
)

logo_frame.pack(

    side="left",

    padx=20
)

logo_frame.pack_propagate(
    False
)


# ============================================================
# DISPLAY LOGO
# ============================================================

if logo is not None:

    logo_label = tk.Label(

        logo_frame,

        image=logo,

        bg=BLUE,

        bd=0
    )

    # VERY IMPORTANT:
    # Keep a reference to the image.
    logo_label.image = logo

else:

    logo_label = tk.Label(

        logo_frame,

        text="SCHOOL\nLOGO",

        font=(
            "Arial",
            14,
            "bold"
        ),

        fg=WHITE,

        bg=BLUE
    )


logo_label.pack(
    expand=True
)


# ============================================================
# SCHOOL INFORMATION
# ============================================================

school_info = tk.Frame(

    header,

    bg=BLUE
)

school_info.pack(

    side="left",

    fill="y",

    pady=20
)


# ============================================================
# SCHOOL TITLE
# ============================================================

title = tk.Label(

    school_info,

    text=(
        "WELCOME TO: "
        "ST PAUL'S BOYS' SENIOR SCHOOL, GATHUKI-INI"
    ),

    font=(
        "Arial",
        27,
        "bold"
    ),

    fg=WHITE,

    bg=BLUE
)

title.pack(
    anchor="w"
)


# ============================================================
# MOTTO
# ============================================================

subtitle = tk.Label(
    school_info,
    text="MOTTO: MOULD THE FUTURE",
    font=(
        "Arial",
        20,
        "italic"
    ),
    fg=GOLD,
    bg=BLUE,
    justify="center"
)

subtitle.pack(
    anchor="center",
    pady=5
)


# ============================================================
# NAVIGATION BAR
# ============================================================

nav = tk.Frame(

    root,

    bg=WHITE,

    height=58
)

nav.pack(
    fill="x"
)

nav.pack_propagate(
    False
)


# ============================================================
# CONTENT AREA
# ============================================================

content = tk.Frame(

    root,

    bg=BACKGROUND
)

content.pack(

    expand=True,

    fill="both"
)


# ============================================================
# CLEAR CONTENT
# ============================================================

def clear_content():

    for widget in content.winfo_children():

        widget.destroy()


# ============================================================
# PAGE TITLE
# ============================================================

def create_page_title(
    title_text,
    subtitle_text=""
):

    title_label = tk.Label(

        content,

        text=title_text,

        font=(
            "Arial",
            26,
            "bold"
        ),

        fg=BLUE,

        bg=BACKGROUND
    )

    title_label.pack(

        pady=(25, 5)
    )


    if subtitle_text:

        subtitle_label = tk.Label(

            content,

            text=subtitle_text,

            font=(
                "Arial",
                12
            ),

            fg="#666666",

            bg=BACKGROUND
        )

        subtitle_label.pack(

            pady=(0, 20)
        )


# ============================================================
# HOME PAGE
# ============================================================

def show_home():

    clear_content()


    # ========================================================
    # SLIDESHOW SECTION
    # ========================================================

    slideshow_frame = tk.Frame(

        content,

        bg=BACKGROUND
    )

    slideshow_frame.pack(

        fill="x",

        pady=15
    )


    # ========================================================
    # SLIDESHOW FRAME
    # ========================================================

    image_frame = tk.Frame(

        slideshow_frame,

        bg="#222222",

        width=SLIDE_WIDTH,

        height=SLIDE_HEIGHT
    )

    image_frame.pack()

    image_frame.pack_propagate(
        False
    )


    # ========================================================
    # IMAGE DISPLAY
    # ========================================================

    image_display = tk.Label(

        image_frame,

        bg="#222222",

        fg=WHITE,

        font=(
            "Arial",
            20,
            "bold"
        )
    )

    image_display.pack(

        expand=True,

        fill="both"
    )


    # ========================================================
    # IMAGE CAPTION
    # ========================================================

    caption = tk.Label(

        slideshow_frame,

        text="",

        font=(
            "Arial",
            13,
            "bold"
        ),

        bg=BACKGROUND,

        fg=BLUE
    )

    caption.pack(
        pady=5
    )


    # ========================================================
    # SLIDE CONTROLS
    # ========================================================

    controls = tk.Frame(

        slideshow_frame,

        bg=BACKGROUND
    )

    controls.pack(
        pady=5
    )


    # ========================================================
    # DISPLAY CURRENT SLIDE
    # ========================================================

    def display_slide():

        global current_slide


        if len(
            slideshow_images
        ) == 0:

            image_display.config(

                text="NO SCHOOL PHOTOS FOUND",

                image=""
            )

            caption.config(

                text=(
                    "Place your school photographs "
                    "inside the 'slideshow' folder."
                )
            )

            return


        image_display.config(

            image=slideshow_images[
                current_slide
            ],

            text=""
        )


        image_display.image = (

            slideshow_images[
                current_slide
            ]

        )


        caption.config(

            text=slideshow_files[
                current_slide
            ]
        )


    # ========================================================
    # NEXT IMAGE
    # ========================================================

    def next_image():

        global current_slide


        if not slideshow_images:

            return


        current_slide += 1


        if current_slide >= len(
            slideshow_images
        ):

            current_slide = 0


        display_slide()


    # ========================================================
    # PREVIOUS IMAGE
    # ========================================================

    def previous_image():

        global current_slide


        if not slideshow_images:

            return


        current_slide -= 1


        if current_slide < 0:

            current_slide = (

                len(slideshow_images) - 1

            )


        display_slide()


    # ========================================================
    # PREVIOUS BUTTON
    # ========================================================

    tk.Button(

        controls,

        text="◀ PREVIOUS",

        command=previous_image,

        bg=BLUE,

        fg=WHITE,

        activebackground=DARK_BLUE,

        activeforeground=WHITE,

        font=(
            "Arial",
            10,
            "bold"
        ),

        relief="flat",

        padx=20,

        pady=7,

        cursor="hand2"
    ).pack(

        side="left",

        padx=10
    )


    # ========================================================
    # NEXT BUTTON
    # ========================================================

    tk.Button(

        controls,

        text="NEXT ▶",

        command=next_image,

        bg=BLUE,

        fg=WHITE,

        activebackground=DARK_BLUE,

        activeforeground=WHITE,

        font=(
            "Arial",
            10,
            "bold"
        ),

        relief="flat",

        padx=20,

        pady=7,

        cursor="hand2"
    ).pack(

        side="left",

        padx=10
    )


    # ========================================================
    # SHOW FIRST IMAGE
    # ========================================================

    display_slide()


    # ========================================================
    # WELCOME STATEMENT
    # ========================================================

    welcome = tk.Label(

        content,

        text=(
            "Mould the Mind. "
            "Shape the Character. "
            "Transform the Future."
        ),

        font=(
            "Arial",
            23,
            "bold"
        ),

        fg=BLUE,

        bg=BACKGROUND
    )

    welcome.pack(
        pady=15
    )


    # ========================================================
    # DESCRIPTION
    # ========================================================

    description = tk.Label(

        content,

        text=(
            "A centre of academic excellence, discipline "
            "and character development where young men "
            "are prepared to mould the future."
        ),

        font=(
            "Arial",
            13
        ),

        fg=TEXT,

        bg=BACKGROUND,

        wraplength=850,

        justify="center"
    )

    description.pack(
        pady=5
    )


    # ========================================================
    # FEATURE CARDS
    # ========================================================

    cards = tk.Frame(

        content,

        bg=BACKGROUND
    )

    cards.pack(
        pady=20
    )


    features = [

        (
            "ACADEMICS",

            "Quality education\n"
            "and experienced teachers"
        ),

        (
            "ADMISSIONS",

            "Join our school\n"
            "and mould your future"
        ),

        (
            "STUDENT LIFE",

            "Sports, clubs,\n"
            "leadership and activities"
        ),

        (
            "FACILITIES",

            "Modern learning\n"
            "and school facilities"
        )

    ]


    for heading, text in features:

        card = tk.Frame(

            cards,

            bg=WHITE,

            width=210,

            height=110,

            highlightbackground="#d5dce5",

            highlightthickness=1
        )

        card.pack(

            side="left",

            padx=7
        )

        card.pack_propagate(
            False
        )


        tk.Label(

            card,

            text=heading,

            font=(
                "Arial",
                13,
                "bold"
            ),

            bg=WHITE,

            fg=BLUE
        ).pack(
            pady=12
        )


        tk.Label(

            card,

            text=text,

            font=(
                "Arial",
                10
            ),

            bg=WHITE,

            fg="#555555",

            justify="center"
        ).pack()


# ============================================================
# ABOUT PAGE
# ============================================================

def show_about():

    clear_content()

    create_page_title(

        "ABOUT OUR SCHOOL",

        "Learn more about St Paul's Boys' Senior School, Gathuki-ini"
    )


    about_text = (

        "St Paul's Boys' Senior School, Gathuki-ini is committed "
        "to providing an environment that supports academic "
        "development, discipline, character formation and "
        "leadership.\n\n"

        "Our aim is to prepare students for future opportunities "
        "by encouraging hard work, responsibility, teamwork "
        "and respect.\n\n"

        "MOTTO\n"
        "MOULD THE FUTURE"
    )


    tk.Label(

        content,

        text=about_text,

        font=(
            "Arial",
            13
        ),

        bg=WHITE,

        fg=TEXT,

        wraplength=850,

        justify="center",

        padx=40,

        pady=30
    ).pack(

        padx=60,

        pady=20
    )


    info_frame = tk.Frame(

        content,

        bg=BACKGROUND
    )

    info_frame.pack(
        pady=15
    )


    create_info_card(

        info_frame,

        "OUR VISION",

        "Become a competitive school whose achievements will be envied by the nation at large."
    )


    create_info_card(

        info_frame,

        "OUR MISSION",

        "To provide quality education that will mould the character of the youth through discipline and hardwork so that they acquire intellectual, moral, spiritual and social standards for a better and productive future."
    )


# ============================================================
# INFORMATION CARD
# ============================================================

def create_info_card(
    parent,
    heading,
    text
):

    card = tk.Frame(

        parent,

        bg=WHITE,

        width=400,

        height=150,

        highlightbackground="#d5dce5",

        highlightthickness=1
    )

    card.pack(

        side="left",

        padx=10
    )

    card.pack_propagate(
        False
    )


    tk.Label(

        card,

        text=heading,

        font=(
            "Arial",
            15,
            "bold"
        ),

        bg=WHITE,

        fg=BLUE
    ).pack(
        pady=15
    )


    tk.Label(

        card,

        text=text,

        font=(
            "Arial",
            10
        ),

        bg=WHITE,

        fg=TEXT,

        wraplength=350,

        justify="center"
    ).pack()


# ============================================================
# ACADEMICS PAGE
# ============================================================

def show_academics():

    clear_content()

    create_page_title(

        "ACADEMICS",

        "Academic programmes and learning at our school"
    )


    subjects = [

        (
            "MATHEMATICS",

            "Developing logical thinking, "
            "problem solving and numerical skills."
        ),

        (
            "SCIENCES",

            "Building scientific knowledge "
            "through theory and practical learning."
        ),

        (
            "LANGUAGES",

            "Developing communication, reading, "
            "writing and presentation skills."
        ),

        (
            "HUMANITIES",

            "Understanding society, history, "
            "geography and responsible citizenship."
        ),

        (
            "ICT",

            "Developing digital literacy and "
            "modern technology skills."
        ),

        (
            "TECHNICAL SUBJECTS",

            "Encouraging practical skills, creativity "
            "and innovation."
        )

    ]


    grid = tk.Frame(

        content,

        bg=BACKGROUND
    )

    grid.pack(
        pady=20
    )


    for index, (heading, text) in enumerate(
        subjects
    ):

        row = index // 3

        column = index % 3


        card = tk.Frame(

            grid,

            bg=WHITE,

            width=260,

            height=140,

            highlightbackground="#d5dce5",

            highlightthickness=1
        )

        card.grid(

            row=row,

            column=column,

            padx=10,

            pady=10
        )

        card.grid_propagate(
            False
        )


        tk.Label(

            card,

            text=heading,

            font=(
                "Arial",
                14,
                "bold"
            ),

            bg=WHITE,

            fg=BLUE
        ).pack(
            pady=15
        )


        tk.Label(

            card,

            text=text,

            font=(
                "Arial",
                10
            ),

            bg=WHITE,

            fg=TEXT,

            wraplength=220,

            justify="center"
        ).pack()


# ============================================================
# ADMISSIONS PAGE
# ============================================================

def show_admissions():

    clear_content()

    create_page_title(

        "ADMISSIONS",

        "Information for students and parents"
    )


    admissions_text = (

        "ADMISSION INFORMATION\n\n"

        "Parents and guardians interested in joining "
        "St Paul's Boys' Senior School Gathuki-ini can contact the "
        "school administration for current admission "
        "requirements and available places.\n\n"

        "GENERAL ADMISSION PROCESS\n\n"

        "1. Contact the school administration.\n"

        "2. Obtain the relevant admission information.\n"

        "3. Complete the required forms.\n"

        "4. Submit the required documentation.\n"

        "5. Follow the instructions provided by the school.\n\n"

        "For the latest admission requirements, please "
        "contact the school directly."
    )


    tk.Label(

        content,

        text=admissions_text,

        font=(
            "Arial",
            13
        ),

        bg=WHITE,

        fg=TEXT,

        justify="left",

        wraplength=800,

        padx=40,

        pady=30
    ).pack(

        padx=80,

        pady=20
    )


    tk.Button(

        content,

        text="CONTACT SCHOOL",

        command=show_contact,

        bg=BLUE,

        fg=WHITE,

        font=(
            "Arial",
            11,
            "bold"
        ),

        relief="flat",

        padx=25,

        pady=10,

        cursor="hand2"
    ).pack(
        pady=10
    )


# ============================================================
# STUDENT LIFE PAGE
# ============================================================

def show_student_life():

    clear_content()

    create_page_title(

        "STUDENT LIFE",

        "Activities that support student development"
    )


    activities = [

        (
            "SPORTS",

            "Football, athletics and other "
            "sporting activities."
        ),

        (
            "CLUBS",

            "Academic, creative and interest-based "
            "student clubs."
        ),

        (
            "LEADERSHIP",

            "Opportunities for students to develop "
            "leadership and responsibility."
        ),

        (
            "MUSIC & TALENT",

            "Opportunities to develop creative "
            "and performing talents."
        ),

        (
            "DEBATE",

            "Developing communication, confidence "
            "and critical thinking."
        ),

        (
            "COMMUNITY",

            "Encouraging teamwork, service and "
            "responsible citizenship."
        )

    ]


    grid = tk.Frame(

        content,

        bg=BACKGROUND
    )

    grid.pack(
        pady=20
    )


    for index, (heading, text) in enumerate(
        activities
    ):

        row = index // 3

        column = index % 3


        card = tk.Frame(

            grid,

            bg=WHITE,

            width=260,

            height=130,

            highlightbackground="#d5dce5",

            highlightthickness=1
        )

        card.grid(

            row=row,

            column=column,

            padx=10,

            pady=10
        )

        card.grid_propagate(
            False
        )


        tk.Label(

            card,

            text=heading,

            font=(
                "Arial",
                14,
                "bold"
            ),

            bg=WHITE,

            fg=BLUE
        ).pack(
            pady=15
        )


        tk.Label(

            card,

            text=text,

            font=(
                "Arial",
                10
            ),

            bg=WHITE,

            fg=TEXT,

            wraplength=220,

            justify="center"
        ).pack()


# ============================================================
# NEWS & EVENTS PAGE
# ============================================================

def show_news():

    clear_content()

    create_page_title(

        "NEWS & EVENTS",

        "School activities and important announcements"
    )


    events = [

        (
            "ACADEMIC ACTIVITIES",

            "School academic activities, examinations "
            "and educational programmes."
        ),

        (
            "SPORTS EVENTS",

            "Inter-school competitions, sports days "
            "and other sporting activities."
        ),

        (
            "SCHOOL EVENTS",

            "Important school functions, meetings "
            "and student activities."
        ),

        (
            "PARENT ACTIVITIES",

            "Information and activities involving "
            "parents and guardians."
        )

    ]


    for heading, text in events:

        event = tk.Frame(

            content,

            bg=WHITE,

            highlightbackground="#d5dce5",

            highlightthickness=1
        )

        event.pack(

            fill="x",

            padx=100,

            pady=8
        )


        tk.Label(

            event,

            text=heading,

            font=(
                "Arial",
                14,
                "bold"
            ),

            bg=WHITE,

            fg=BLUE
        ).pack(

            anchor="w",

            padx=20,

            pady=(12, 3)
        )


        tk.Label(

            event,

            text=text,

            font=(
                "Arial",
                11
            ),

            bg=WHITE,

            fg=TEXT
        ).pack(

            anchor="w",

            padx=20,

            pady=(0, 12)
        )


# ============================================================
# GALLERY PAGE
# ============================================================

def show_gallery():

    clear_content()

    create_page_title(

        "SCHOOL GALLERY",

        "Photos from our school"
    )


    if len(
        slideshow_images
    ) == 0:

        tk.Label(

            content,

            text="NO GALLERY IMAGES FOUND",

            font=(
                "Arial",
                18,
                "bold"
            ),

            bg=BACKGROUND,

            fg="#777777"
        ).pack(
            pady=80
        )

        return


    gallery_frame = tk.Frame(

        content,

        bg=BACKGROUND
    )

    gallery_frame.pack(
        pady=20
    )


    columns = 3


    for index, photo in enumerate(
        slideshow_images
    ):

        row = index // columns

        column = index % columns


        image_label = tk.Label(

            gallery_frame,

            image=photo,

            bg="#222222",

            bd=2,

            relief="solid"
        )

        image_label.grid(

            row=row,

            column=column,

            padx=8,

            pady=8
        )

        image_label.image = photo


# ============================================================
# CONTACT PAGE
# ============================================================

def show_contact():

    clear_content()

    create_page_title(

        "CONTACT US",

        "We would be happy to hear from you"
    )


    contact_frame = tk.Frame(

        content,

        bg=WHITE,

        highlightbackground="#d5dce5",

        highlightthickness=1,

        padx=50,

        pady=30
    )

    contact_frame.pack(

        padx=100,

        pady=20
    )


    contact_information = [

        (
            "SCHOOL",

            "St Paul's Boys' Senior School, Gathuki-ini"
        ),

        (
            "PHONE",

            "0722321513/ 0721118572 "
        ),

        (
            "EMAIL",

            "stpaulsboyz@gmail.com"
        ),

        (
            "ADDRESS",

            "73-10200, Murang'a"
        ),

        (
            "MOTTO",

            "MOULD THE FUTURE"
        )

    ]


    for heading, value in contact_information:

        row = tk.Frame(

            contact_frame,

            bg=WHITE
        )

        row.pack(

            fill="x",

            pady=8
        )


        tk.Label(

            row,

            text=heading + ":",

            font=(
                "Arial",
                11,
                "bold"
            ),

            bg=WHITE,

            fg=BLUE,

            width=12,

            anchor="w"
        ).pack(
            side="left"
        )


        tk.Label(

            row,

            text=value,

            font=(
                "Arial",
                11
            ),

            bg=WHITE,

            fg=TEXT,

            anchor="w"
        ).pack(
            side="left"
        )


# ============================================================
# SCHOOL INFORMATION PAGE
# ============================================================

def show_information():

    clear_content()

    create_page_title(

        "SCHOOL INFORMATION",

        "Important information about our school"
    )


    information = [

        (
            "SCHOOL NAME",

            "St Paul's Boys' Senior School, Gathuki-ini"
        ),

        (
            "MOTTO",

            "MOULD THE FUTURE"
        ),

        (
            "LOCATION",

            "17km From Murang'a Town, off Murang'a-Kiriaini Road"
        ),

        (
            "SCHOOL TYPE",

            "Boys Senior School"
        ),

        (
            "FOCUS",

            "Academic excellence, discipline, "
            "character and leadership"
        )

    ]


    table = tk.Frame(

        content,

        bg=WHITE
    )

    table.pack(

        padx=120,

        pady=20
    )


    for heading, value in information:

        row = tk.Frame(

            table,

            bg=WHITE
        )

        row.pack(
            fill="x"
        )


        tk.Label(

            row,

            text=heading,

            font=(
                "Arial",
                11,
                "bold"
            ),

            bg=BLUE,

            fg=WHITE,

            width=25,

            anchor="w",

            padx=10,

            pady=10
        ).pack(
            side="left"
        )


        tk.Label(

            row,

            text=value,

            font=(
                "Arial",
                11
            ),

            bg="#f8fafc",

            fg=TEXT,

            width=60,

            anchor="w",

            padx=10,

            pady=10
        ).pack(
            side="left"
        )


# ============================================================
# NAVIGATION BUTTON
# ============================================================

def create_nav_button(
    text,
    command
):

    button = tk.Button(

        nav,

        text=text,

        command=command,

        font=(
            "Arial",
            10,
            "bold"
        ),

        bg=WHITE,

        fg=BLUE,

        activebackground=BLUE,

        activeforeground=WHITE,

        relief="flat",

        bd=0,

        padx=14,

        pady=10,

        cursor="hand2"
    )

    button.pack(
        side="left"
    )

    return button


# ============================================================
# NAVIGATION BUTTONS
# ============================================================

create_nav_button(
    "HOME",
    show_home
)

create_nav_button(
    "ABOUT",
    show_about
)

create_nav_button(
    "ACADEMICS",
    show_academics
)

create_nav_button(
    "ADMISSIONS",
    show_admissions
)

create_nav_button(
    "STUDENT LIFE",
    show_student_life
)

create_nav_button(
    "NEWS & EVENTS",
    show_news
)

create_nav_button(
    "GALLERY",
    show_gallery
)

create_nav_button(
    "CONTACT",
    show_contact
)

create_nav_button(
    "SCHOOL INFO",
    show_information
)


# ============================================================
# FOOTER
# ============================================================

footer = tk.Frame(

    root,

    bg=BLUE,

    height=45
)

footer.pack(

    fill="x"
)

footer.pack_propagate(
    False
)


footer_label = tk.Label(

    footer,

    text=(
        "© 2026 St Paul's Boys' Senior School, Gathuki-ini"
        "  |  MOULD THE FUTURE"
    ),

    bg=BLUE,

    fg=WHITE,

    font=(
        "Arial",
        10
    )
)

footer_label.pack(
    expand=True
)


# ============================================================
# AUTOMATIC SLIDESHOW
# ============================================================
#
# We use a simple global reference to the slideshow display.
# This is much more reliable than searching through widgets.
#
# ============================================================

image_display_widget = None
caption_widget = None


# ============================================================
# AUTOMATIC SLIDESHOW FUNCTION
# ============================================================

def automatic_slideshow():

    global current_slide


    if len(
        slideshow_images
    ) > 0:

        current_slide += 1


        if current_slide >= len(
            slideshow_images
        ):

            current_slide = 0


        try:

            if (
                image_display_widget
                and
                image_display_widget.winfo_exists()
            ):

                image_display_widget.config(

                    image=slideshow_images[
                        current_slide
                    ],

                    text=""
                )

                image_display_widget.image = (

                    slideshow_images[
                        current_slide
                    ]

                )


            if (
                caption_widget
                and
                caption_widget.winfo_exists()
            ):

                caption_widget.config(

                    text=slideshow_files[
                        current_slide
                    ]
                )


        except Exception:

            pass


    # --------------------------------------------------------
    # CHANGE IMAGE EVERY 4 SECONDS
    # --------------------------------------------------------

    root.after(

        4000,

        automatic_slideshow
    )


# ============================================================
# MODIFY SHOW_HOME SO AUTOMATIC SLIDESHOW CAN ACCESS IMAGE
# ============================================================

# We save the original function.
_original_show_home = show_home


def show_home_with_slideshow():

    global image_display_widget
    global caption_widget

    # Run the normal home page.
    _original_show_home()

    # Find the slideshow image and caption widgets.
    #
    # Instead of searching deeply through every widget,
    # we identify them based on their position and size.

    image_display_widget = None
    caption_widget = None


    try:

        # The first Frame inside content is slideshow_frame.
        children = content.winfo_children()

        if len(children) > 0:

            slideshow_frame = children[0]

            if isinstance(
                slideshow_frame,
                tk.Frame
            ):

                slideshow_children = (
                    slideshow_frame.winfo_children()
                )


                # First child is image_frame.
                if len(slideshow_children) > 0:

                    image_frame = (
                        slideshow_children[0]
                    )

                    if isinstance(
                        image_frame,
                        tk.Frame
                    ):

                        image_children = (
                            image_frame.winfo_children()
                        )

                        if len(image_children) > 0:

                            image_display_widget = (
                                image_children[0]
                            )


                # Second child is caption.
                if len(slideshow_children) > 1:

                    caption_widget = (
                        slideshow_children[1]
                    )


    except Exception:

        image_display_widget = None
        caption_widget = None


# Replace HOME command with improved version.
show_home = show_home_with_slideshow


# ============================================================
# START WITH HOME PAGE
# ============================================================

show_home()


# ============================================================
# START AUTOMATIC SLIDESHOW
# ============================================================

root.after(

    4000,

    automatic_slideshow
)


# ============================================================
# RUN APPLICATION
# ============================================================

root.mainloop()