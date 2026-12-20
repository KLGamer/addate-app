import flet as ft
from flet import Text, Button, TextField, IconButton
from flet import Row, Column, Container
import requests
import asyncio
import datetime
from dateutil.relativedelta import relativedelta
import threading
from tmdbv3api import TMDb, Movie
import csv
import json
import socket
import time
import os
import certifi
import argparse

""" ANDROID MODE: ON """

# async def notifyWindows(page: ft.Page):
#     try:
#         import ctypes
#         import webbrowser

#         cards = []
#         async def disappear (e: ft.Control):
#             for x in cards:
#                 x.opacity = 0
#                 page.update()
#                 await asyncio.sleep(0.3)
            
#             await asyncio.sleep(1)
#             await page.window.close()
        
#         def searchRatings(e):
#             webbrowser.open(f"https://www.google.com/search?q={e.control.data} ratings")

#         def delete_card(e):
#             id, section, name, release = e.control.data
            
#             rowsTemp = []
#             with open('assets/watchlist.csv', 'r') as file:
#                 reader = csv.reader(file)
#                 for row in reader:
#                     rowsTemp.append(row)
#             for row in rowsTemp:
#                 if row[0] == id and row[1] == section and row[2] == name and row[3] == release:
#                     rowsTemp.remove(row)

#             with open('assets/watchlist.csv', 'w', newline='') as file:
#                 writer = csv.writer(file)
#                 writer.writerows(rowsTemp)

#             e.control.icon = ft.Icons.CHECK_BOX
#             e.control.bgcolor = ft.Colors.LIGHT_GREEN_ACCENT
#             page.update()

#             refreshnoti()

#         async def closewindow():
#             await page.window.close()

#         def refreshnoti():
#             rows = []
#             show = []
#             with open('assets/watchlist.csv', 'r') as file:
#                 reader = csv.reader(file)
#                 for row in reader:
#                     rows.append(row)
#             for row in rows:
#                 today = datetime.date.today()
#                 releaseDate = row[3].split(" ")
#                 releaseDate = datetime.date(int(releaseDate[2]), int(monthConverterInv[releaseDate[1]]), int(releaseDate[0]))
#                 diff = relativedelta(releaseDate, today)
#                 if diff.years == 0 and diff.months == 0:
#                     if diff.days == 1:
#                         row.append('Tomorrow')
#                         row.append(ft.Colors.LIGHT_GREEN_ACCENT)
#                         show.append(row)
#                     elif diff.days == 0:
#                         row.append('Today')
#                         row.append(ft.Colors.ORANGE_ACCENT)
#                         show.append(row)
#                     elif diff.days == -1:
#                         row.append('Yesterday')
#                         row.append(ft.Colors.RED_ACCENT)
#                         show.append(row)
#             if show == []:
#                 page.run_task(closewindow)
#             user32 = ctypes.windll.user32
#             Swidth = user32.GetSystemMetrics(0)
#             Sheight = user32.GetSystemMetrics(1)
#             page.clean()
#             page.window.width = 550
#             page.window.height = 35
#             page.window.always_on_top = True
#             page.window.frameless = True
#             page.bgcolor = ft.Colors.TRANSPARENT
#             page.window.bgcolor = ft.Colors.TRANSPARENT
#             page.window.left = Swidth - 560
#             page.window.top = Sheight - 45
#             page.vertical_alignment = ft.MainAxisAlignment.END
#             page.update()

#             hidebutton = Button(ft.Text("Close"), bgcolor=ft.Colors.BLACK_54, on_click=disappear, expand=1, color=ft.Colors.WHITE, icon=ft.Icons.HIDE_IMAGE, animate_opacity=ft.Animation(1000, ft.AnimationCurve.EASE_OUT), style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(side=ft.BorderSide(2, color=ft.Colors.GREY_900), radius=15), mouse_cursor=ft.MouseCursor.CLICK))
#             page.add(Row(hidebutton))
#             cards.append(hidebutton)

#             for x in show:
#                 color = ft.Colors.BLACK_54
                
#                 cover = ft.Image(src=x[4], border_radius=8, error_content='assets/NoPoster.png')

#                 title = Text(x[2], size=29, weight=ft.FontWeight.BOLD)
#                 if len(title.value) > 53 and page.platform != ft.PagePlatform.ANDROID:
#                     title.value = title.value[:50] + '...'

#                 releaseText = Text("Release Date: ", opacity=0.5, margin=ft.Margin.only(top=-10))
#                 release = Text(x[3], margin=ft.Margin.only(top=-10))
#                 topcard = Column(
#                     [
#                         title, 
#                         releaseText, 
#                         release
#                     ]
#                 )

#                 timer = Column([Text("Releases: ", opacity=0.5, margin=ft.Margin.only(bottom=-15)), Text(x[5], font_family='consolas', size=40, weight='bold', color=x[6], margin=ft.Margin.only(bottom=-8))])
#                 delete = IconButton(icon=ft.Icons.DELETE_FOREVER, margin=ft.Margin.only(right=5, bottom=-15), bgcolor=ft.Colors.RED, style=ft.ButtonStyle(
#                     shape=ft.RoundedRectangleBorder(radius=10),
#                     mouse_cursor=ft.MouseCursor.CLICK,
#                     color=ft.Colors.WHITE
#                 ), data=(x[0], x[1], x[2], x[3]), on_click=delete_card)

#                 bottomcard = Row(
#                     [timer, delete], alignment=ft.MainAxisAlignment.SPACE_BETWEEN
#                 )

#                 searchRatingButton = Button(
#                     Text("Ratings", weight='bold', font_family='consolas'),
#                     icon=ft.Icons.SEARCH, 
#                     style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius.only(bottom_left=7, bottom_right=7)), bgcolor=ft.Colors.with_opacity(0.65, ft.Colors.BLACK), color=ft.Colors.WHITE, mouse_cursor=ft.MouseCursor.CLICK),
#                     width=150,
#                     bottom=0,
#                     data=x[2],
#                     on_click=searchRatings,
#                     visible=False
#                 )

#                 if x[6] == ft.Colors.RED_ACCENT or x[6] == ft.Colors.ORANGE_ACCENT:
#                     searchRatingButton.visible = True
                
#                 card = Row(
#                     [
#                         ft.Stack(
#                             [
#                                 cover,
#                                 searchRatingButton
#                             ]
#                         ),
#                         Column(
#                             [
#                                 topcard,
#                                 bottomcard
#                             ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, expand=1
#                         )
#                     ], height=200, alignment=ft.MainAxisAlignment.START
#                 )

#                 final_card = Container(card, bgcolor=color, padding=10, border=ft.Border.all(2, ft.Colors.GREY_900), border_radius=15, animate_opacity=ft.Animation(1000, ft.AnimationCurve.EASE_OUT))
#                 cards.append(final_card)

#                 page.add(
#                     final_card
#                 )
#                 page.window.height = page.window.height + 240
#                 page.window.top = page.window.top - 240
#                 page.update()

#         refreshnoti()
#     except Exception as E:
#         page.add(Text(E))

# def add_to_startup(shortcut_name="Addate"):
#     import sys, win32com.client
#     # 1. Determine the path of the executable or script
#     if getattr(sys, 'frozen', False):
#         # Running as compiled PyInstaller executable
#         application_path = sys.executable
#     else:
#         # Running as a normal Python script
#         application_path = os.path.abspath(__file__)

#     # 2. Get the current user's Startup folder
#     startup_folder = os.path.join(
#         os.getenv('APPDATA'), 
#         r'Microsoft\Windows\Start Menu\Programs\Startup'
#     )
    
#     # 3. Define the full path for the .lnk file
#     shortcut_path = os.path.join(startup_folder, f"{shortcut_name}.lnk")

#     try:
#         # 4. Interface with the Windows Script Host to create the shortcut
#         shell = win32com.client.Dispatch("WScript.Shell")
#         shortcut = shell.CreateShortCut(shortcut_path)
        
#         shortcut.Targetpath = application_path
#         shortcut.Arguments = "--startup"
#         shortcut.WorkingDirectory = os.path.dirname(application_path)
#         shortcut.IconLocation = application_path # Uses the .exe's icon
        
#         shortcut.save()
#         print(f"Successfully created startup shortcut at: {shortcut_path}")
        
#     except Exception as e:
#         print(f"Failed to create shortcut: {e}")

os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

CLIENT_ID = 'f81p265haqlwitwe7fjja1hfzkcrpo'
CLIENT_SECRET = '58mtfxja7smgx6vb76y3ua37vg8d15'
monthConverter = {
    "01": "January",
    "02": "February",
    "03": "March",
    "04": "April",
    "05": "May",
    "06": "June",
    "07": "July",
    "08": "August",
    "09": "September",
    "10": "October",
    "11": "November",
    "12": "December"
}
monthConverterInv = {
    "January" : "01",
    "February" : "02",
    "March" : "03",
    "April" : "04",
    "May" : "05",
    "June" : "06",
    "July" : "07",
    "August" : "08",
    "September" : "09",
    "October" : "10",
    "November" : "11",
    "December" : "12"
}
tmdbGenres = {
    28: "Action",
    12: "Adventure",
    16: "Animation",
    35: "Comedy",
    80: "Crime",
    99: "Documentary",
    18: "Drama",
    10751: "Family",
    14: "Fantasy",
    36: "History",
    27: "Horror",
    10402: "Music",
    9648: "Mystery",
    10749: "Romance",
    878: "Sci-Fi",
    10770: "TV Movie",
    53: "Thriller",
    10752: "War",
    37: "Western"
}

def main(page: ft.Page):
    hf = ft.HapticFeedback()
    async def vibrate():
        await hf.vibrate()
    async def vibrateError():
        await hf.vibrate()
        await hf.vibrate()
    def relative_sizing():
        game.width = page.width/2.75
        movie.width = page.width/2.75
        name.width = ((page.width/2.75)*2 + 20)-108
        date.width = (((page.width/2.75)*2 + 20)/3)-24
        month.width = (((page.width/2.75)*2 + 20)/3)+27
        year.width = (((page.width/2.75)*2 + 20)/3)-24
        addmovie.width=page.width/2.5
    page.on_resize = relative_sizing

    async def centerPage():
        await page.window.center()
        page.update()

    # FUNCTIONS --------------------------------------
    async def launchurl(e):
        await ft.UrlLauncher().launch_url(e)

    def run_server():
        server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        server.bind(('0.0.0.0', 9999))

        while True:
            data, addr = server.recvfrom(65535)
            new_rows = json.loads(data.decode('utf-8'))
            rows = []
            with open('assets/watchlist.csv', 'r') as file:
                reader = csv.reader(file)
                for row in reader:
                    rows.append(row)
            
            for i in new_rows:
                rows.append(i)

            cleaned_rows = []
            for i in rows:
                if i not in cleaned_rows:
                    cleaned_rows.append(i)

            with open('assets/watchlist.csv', 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(cleaned_rows)

            server.sendto(json.dumps(cleaned_rows).encode('utf-8'), addr)
            page.run_task(open_list)
            page.run_task(vibrateError)
    if page.platform == ft.PagePlatform.ANDROID:
        threading.Thread(target=run_server, daemon=True).start()

    async def sync():
        page.clean()
        page.title = "Addate - Sync"
        page.window.icon = os.path.abspath("assets/icons/icon2.ico")
        page.window.width = 550
        page.window.height = 550
        page.theme_mode = ft.ThemeMode.DARK
        page.bgcolor = "#141414"
        page.scroll = None
        page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        page.bottom_appbar = None
        def handle_floater():
            page.clean()
            page.title = "Addate - Sync"
            page.window.icon = os.path.abspath("assets/icons/icon2.ico")
            page.window.width = 550
            page.window.height = 550
            page.theme_mode = ft.ThemeMode.DARK
            page.bgcolor = "#141414"
            page.scroll = None
            page.horizontal_alignment = ft.CrossAxisAlignment.START
            page.vertical_alignment = ft.MainAxisAlignment.CENTER
            page.floating_action_button = ft.FloatingActionButton(
                icon=ft.Icons.ARROW_BACK_IOS_NEW,
                on_click=sync,
                bgcolor=ft.Colors.YELLOW_ACCENT_700,
                foreground_color=ft.Colors.WHITE,
                mouse_cursor=ft.MouseCursor.CLICK
            )
            page.update()
            page.add(
                ft.Text("""
Instructions on how to sync your DateList across your PC and your Android app:

1. Make sure your PC and Android are connected to the same wifi.
2. Use Hotspot if wifi is not available.
3. Open Addate on your android.
4. Wait on the previous loading page, it will connect automatically.
5. If it is taking too long, Try restarting the Android app while staying on the previous loading page.
""")
            )
            page.update()
        page.floating_action_button = ft.FloatingActionButton(
            icon=ft.Icons.INFO,
            on_click=handle_floater,
            bgcolor=ft.Colors.YELLOW_ACCENT_700,
            foreground_color=ft.Colors.WHITE,
            mouse_cursor=ft.MouseCursor.CLICK
        )
        page.update()

        if page.platform != ft.PagePlatform.ANDROID:
            page.run_task(centerPage)

        loadingGif = ft.Image('assets/loading.gif', width=250, offset=ft.Offset(-0.075, 0))
        loadingText = ft.Text("Connecting to nearby android...")

        if page.platform != ft.PagePlatform.ANDROID:
            header = ft.Row(IconButton(icon=ft.Icons.ARROW_BACK_IOS_NEW, bgcolor=ft.Colors.RED_700, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK), on_click=open_list), alignment=ft.MainAxisAlignment.END)
        page.add(
            header,
            ft.Row(ft.Column(
                [loadingGif, loadingText], expand=1, horizontal_alignment=ft.CrossAxisAlignment.CENTER, alignment=ft.MainAxisAlignment.CENTER, margin=ft.Margin.only(top=-100)
            ), vertical_alignment=ft.CrossAxisAlignment.CENTER, expand=1, alignment=ft.MainAxisAlignment.CENTER
            )
        )
        page.update()

        async def showError():
            loadingText.value = 'No Android device found! Trying again...'
            loadingGif.src = 'assets/cross.gif'
            loadingGif.offset = ft.Offset(-0.04, 0.15)
            page.update()

        async def showSuccess():
            loadingText.value = 'Successfuly synced with a device!'
            loadingGif.offset = ft.Offset(-0.01, 0.2)
            loadingGif.src = 'assets/tick.gif'
            page.update()
        
        async def showNormal():
            loadingGif.src = 'assets/loading.gif'
            loadingGif.offset = ft.Offset(-0.075, 0.1)
            loadingText.value = 'Connecting to nearby android...'
            page.update()
        
        def connectclient():
            while True:
                page.run_task(showNormal)
                client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                client.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

                rows = []
                with open('assets/watchlist.csv', 'r') as file:
                    reader = csv.reader(file)
                    for row in reader:
                        rows.append(row)

                client.sendto(json.dumps(rows).encode('utf-8'), ("255.255.255.255", 9999))
                client.settimeout(5.0)

                try:
                    cleaned_rows, addr = client.recvfrom(65535)
                    print(f"Received reply from Android at: {addr}")
                    with open('assets/watchlist.csv', 'w', newline='') as file:
                        writer = csv.writer(file)
                        writer.writerows(json.loads(cleaned_rows.decode('utf-8')))
                    break
                except:
                    page.run_task(showError)
                    time.sleep(2)
            page.run_task(showSuccess)
            time.sleep(2)
            page.run_task(open_list)

        threading.Thread(target=connectclient, daemon=True).start()


    async def open_list():        
        page.clean()
        page.title = "Addate - DateList"
        page.window.icon = os.path.abspath("assets/icons/icon2.ico")
        page.window.width = 550
        page.window.height = 950
        page.theme_mode = ft.ThemeMode.DARK
        page.bgcolor = "#141414"
        page.scroll = ft.ScrollMode.AUTO
        page.floating_action_button = None
        page.update()

        async def save_csv():
            if page.platform == ft.PagePlatform.ANDROID: await hf.vibrate()
            with open('assets/watchlist.csv', 'rb') as file:
                sourceBytes = file.read()

            await ft.FilePicker().save_file(
                initial_directory='/downloads',
                file_name='watchlist.csv',
                src_bytes=sourceBytes,
                allowed_extensions=['csv'],
                dialog_title="Exporting Your List as an Excel Sheet..."
            )


        if page.platform != ft.PagePlatform.ANDROID:
            await page.window.center()
            header = Row(
                [
                    Row([IconButton(icon=ft.Icons.ARROW_BACK_IOS_NEW, bgcolor=ft.Colors.RED_700, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK), on_click=addHome),
                        Text('DateList', weight='bold', size=25)
                    ]),
                    Row(
                        [
                            IconButton(icon=ft.Icons.SYNC, bgcolor=ft.Colors.RED_700, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK), on_click=sync),
                            IconButton(icon=ft.Icons.DOWNLOAD, bgcolor=ft.Colors.RED_700, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK), on_click=save_csv)
                        ]
                    )
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            )
        else:
            page.run_task(vibrate)
            header = Row(
                [
                    Row([IconButton(icon=ft.Icons.ARROW_BACK_IOS_NEW, bgcolor=ft.Colors.RED_700, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK), on_click=lambda: (addHome(), page.run_task(vibrate))),
                        Text('DateList', weight='bold', size=25)
                    ]),
                    Row(
                        [
                            IconButton(icon=ft.Icons.DOWNLOAD, bgcolor=ft.Colors.RED_700, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK), on_click=save_csv)
                        ]
                    )
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, margin=ft.Margin.only(top=48)
            )

        def changeState(e: Text):
            if page.platform == ft.PagePlatform.ANDROID: page.run_task(vibrate)
            global state
            if e.value == 'Games':
                state = 'games'
                gamesSection.opacity = 1
                moviesSection.opacity = 0.5
            else:
                state = 'movies'
                moviesSection.opacity = 1
                gamesSection.opacity = 0.5
            refresh()
            page.update()


        global state
        state = 'games'
        gamesSection = Text("Games", text_align=ft.TextAlign.CENTER, size=20, weight=ft.FontWeight.BOLD, expand=1, opacity=0.5)
        moviesSection = Text("Movies", text_align=ft.TextAlign.CENTER, size=20, weight=ft.FontWeight.BOLD, expand=1, opacity=0.5)
        gamesSection.opacity = 1
        page.bottom_appbar = ft.BottomAppBar(content=Row(
                [Container(gamesSection, on_click=lambda: changeState(gamesSection), expand=1), Container(moviesSection, on_click=lambda: changeState(moviesSection), expand=1)], expand=1
            ), bgcolor=ft.Colors.GREY_900, height=70)

        def handle_timer(releaseDate: str):
            if page.platform != ft.PagePlatform.ANDROID:
                timerSize = 30
            else:
                timerSize = 24
                
            today = datetime.date.today()
            releaseDate = releaseDate.split(" ")
            releaseDate = datetime.date(int(releaseDate[2]), int(monthConverterInv[releaseDate[1]]), int(releaseDate[0]))
            diff = relativedelta(releaseDate, today)

            if diff.years <= 0 and diff.months <= 0:
                if diff.days <= 0:
                    countdown = Text(f'{diff.years}Y {diff.months}M {diff.days}D', font_family='consolas', size=timerSize, weight='bold', color=ft.Colors.RED_ACCENT)
                    return countdown
                else:
                    countdown = Text(f'{diff.years}Y {diff.months}M {diff.days}D', font_family='consolas', size=timerSize, weight='bold', color=ft.Colors.ORANGE_ACCENT)
                    return countdown
            else:
                countdown = Text(f'{diff.years}Y {diff.months}M {diff.days}D', font_family='consolas', size=timerSize, weight='bold', color=ft.Colors.LIGHT_GREEN_ACCENT)
                return countdown

        def delete_card(e):
            if page.platform == ft.PagePlatform.ANDROID: page.run_task(vibrateError)
            id, section, name, release = e.control.data
            
            rowsTemp = []
            with open('assets/watchlist.csv', 'r') as file:
                reader = csv.reader(file)
                for row in reader:
                    rowsTemp.append(row)
            for row in rowsTemp:
                if row[0] == id and row[1] == section and row[2] == name and row[3] == release:
                    rowsTemp.remove(row)

            with open('assets/watchlist.csv', 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(rowsTemp)

            refresh()

        def search_ratings(e):
            page.run_task(launchurl, f"https://www.google.com/search?q={e.control.data} ratings")

        def refresh():
            rows = []
            with open('assets/watchlist.csv', 'r') as file:
                reader = csv.reader(file)
                for row in reader:
                    rows.append(row)
            global state
            page.clean()
            page.add(header)
            page.update()
            if state == 'games':
                for x in rows:
                    color = ft.Colors.BLACK_54
                    if x[1] == 'game':
                        cover = ft.Image(src=x[4], border_radius=8, error_content='assets/NoPoster.png')

                        title = Text(x[2], size=29, weight=ft.FontWeight.BOLD)
                        if len(title.value) > 42 and page.platform != ft.PagePlatform.ANDROID:
                            title.value = title.value[:39] + '...'
                        
                        if len(title.value) > 35 and page.platform == ft.PagePlatform.ANDROID:
                            title.value = title.value[:32] + '...'

                        releaseText = Text("Release Date: ", opacity=0.5, margin=ft.Margin.only(top=-10))
                        release = Text(x[3], margin=ft.Margin.only(top=-10))
                        topcard = Column(
                            [
                                title, 
                                releaseText, 
                                release
                            ]
                        )

                        if page.platform == ft.PagePlatform.ANDROID:
                            title.size = 25

                        timer = Column([Text("Releases In: ", opacity=0.5, margin=ft.Margin.only(bottom=-15)), handle_timer(x[3])])
                        delete = IconButton(icon=ft.Icons.DELETE_FOREVER, margin=ft.Margin.only(right=5), bgcolor=ft.Colors.RED, style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=10),
                            mouse_cursor=ft.MouseCursor.CLICK,
                            color=ft.Colors.WHITE
                        ), data=(x[0], x[1], x[2], x[3]), on_click=delete_card)

                        bottomcard = Row(
                            [timer, delete], alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                        )

                        searchRatingButton = Button(
                            Text("Ratings", weight='bold', font_family='consolas'),
                            icon=ft.Icons.SEARCH, 
                            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius.only(bottom_left=7, bottom_right=7)), bgcolor=ft.Colors.with_opacity(0.65, ft.Colors.BLACK), color=ft.Colors.WHITE, mouse_cursor=ft.MouseCursor.CLICK),
                            width=150,
                            bottom=0,
                            data=x[2],
                            on_click=search_ratings,
                            visible=False
                        )

                        if handle_timer(x[3]).color == ft.Colors.RED_ACCENT:
                            searchRatingButton.visible = True

                        if page.platform == ft.PagePlatform.ANDROID:
                            searchRatingButton.bottom = -5
                        
                        card = Row(
                            [
                                ft.Stack(
                                    [
                                        cover,
                                        searchRatingButton
                                    ]
                                ),
                                Column(
                                    [
                                        topcard,
                                        bottomcard
                                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, expand=1
                                )
                            ], height=200, alignment=ft.MainAxisAlignment.START
                        )
                        page.add(Container(card, bgcolor=color, padding=10, border=ft.Border.all(2, ft.Colors.GREY_900), border_radius=15))
                        page.update()
            else:
                for x in rows:
                    color = ft.Colors.BLACK_54
                    if x[1] == 'movie':
                        cover = ft.Image(src=x[4], border_radius=8, width=150, fit=ft.BoxFit.FIT_WIDTH, error_content='assets/NoPoster.png')

                        title = Text(x[2], size=29, weight=ft.FontWeight.BOLD)
                        if len(title.value) > 42 and page.platform != ft.PagePlatform.ANDROID:
                            title.value = title.value[:39] + '...'
                        
                        if len(title.value) > 35 and page.platform == ft.PagePlatform.ANDROID:
                            title.value = title.value[:32] + '...'

                        releaseText = Text("Release Date: ", opacity=0.5, margin=ft.Margin.only(top=-10))
                        release = Text(x[3], margin=ft.Margin.only(top=-10))
                        topcard = Column(
                            [
                                title, 
                                releaseText, 
                                release
                            ]
                        )

                        if page.platform == ft.PagePlatform.ANDROID:
                            title.size = 25

                        timer = Column([Text("Releases In: ", opacity=0.5, margin=ft.Margin.only(bottom=-15)), handle_timer(x[3])])
                        delete = IconButton(icon=ft.Icons.DELETE_FOREVER, margin=ft.Margin.only(right=5), bgcolor=ft.Colors.RED, style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=10),
                            mouse_cursor=ft.MouseCursor.CLICK,
                            color=ft.Colors.WHITE
                        ), data=(x[0], x[1], x[2], x[3]), on_click=delete_card)

                        bottomcard = Row(
                            [timer, delete], alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                        )

                        searchRatingButton = Button(
                            Text("Ratings", weight='bold', font_family='consolas'),
                            icon=ft.Icons.SEARCH, 
                            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius.only(bottom_left=7, bottom_right=7)), bgcolor=ft.Colors.with_opacity(0.65, ft.Colors.BLACK), color=ft.Colors.WHITE, mouse_cursor=ft.MouseCursor.CLICK),
                            width=150,
                            bottom=0,
                            data=x[2],
                            on_click=search_ratings,
                            visible=False
                        )

                        if handle_timer(x[3]).color == ft.Colors.RED_ACCENT:
                            searchRatingButton.visible = True

                        if page.platform == ft.PagePlatform.ANDROID:
                            searchRatingButton.bottom = -5
                        
                        card = Row(
                            [
                                ft.Stack(
                                    [
                                        cover,
                                        searchRatingButton
                                    ]
                                ),
                                Column(
                                    [
                                        topcard,
                                        bottomcard
                                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, expand=1
                                )
                            ], height=200, alignment=ft.MainAxisAlignment.START
                        )
                        page.add(Container(card, bgcolor=color, padding=10, border=ft.Border.all(2, ft.Colors.GREY_900), border_radius=15))
            page.update()

        refresh()
        page.update()

    global searchType
    searchType = None
    global reg
    reg = None
    global cov
    cov = 'assets/NoPoster.png'

    async def addentry(name_, release: str, reg, cov='assets/NoPoster.png'):
        global searchType
        if all([name_, release]) and searchType != None:
            date_, temp, year_ = release.split(" ")
            try:
                if len(date_) <= 2:
                    if int(date_) > 31: raise
                else:
                    raise
                if len(year_) == 4:
                    int(year_)
                else:
                    raise

                if page.platform == ft.PagePlatform.ANDROID:
                    addmovie.bgcolor = ft.Colors.RED_600
                    page.update()
                    await hf.vibrate()
                if reg==None: reg = "None"
                with open('assets/watchlist.csv', 'a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([reg, searchType, name_, release, cov])

                title.value = 'Added New Date.'
                title.color = ft.Colors.GREEN_600
                page.update()
                name.value = ''
                date.value = ''
                month.value = ''
                year.value = ''
                await name.focus()
                if page.platform == ft.PagePlatform.ANDROID:
                    addmovie.bgcolor = ft.Colors.TRANSPARENT
                page.update()
                await asyncio.sleep(3)
                title.value = 'Add a New Date'
                title.color = None
                page.update()

            except:
                if page.platform == ft.PagePlatform.ANDROID: page.run_task(vibrateError)
                title.value = 'Inaccurate Date'
                title.color = ft.Colors.RED_ACCENT
                page.update()
                await asyncio.sleep(2)
                title.value = 'Add a New Date'
                title.color = None
                page.update()
        else:
            if page.platform == ft.PagePlatform.ANDROID: page.run_task(vibrateError)
            title.value = 'Please Fill all Entries'
            title.color = ft.Colors.RED_ACCENT
            page.update()
            await asyncio.sleep(2)
            title.value = 'Add a New Date'
            title.color = None
            page.update()
       
    def fill(Fname, Frelease, uniID, cover: str):
        name.value = Fname
        if Frelease == 'No release date found.'.split(" "):
            pass
        else:
            date.value = Frelease[0]
            month.value = Frelease[1]
            year.value = Frelease[2]
        page.update()
        global reg
        reg = uniID
        global cov
        cov = cover.replace('t_1080p', 't_720p')
        # cov = cov.replace('original', 'w154')
        
    def open_res(title, release, rating, rating_count, cover, backdrop, summary, genres, uniID):
        page.run_task(vibrate)
        if page.platform != ft.PagePlatform.ANDROID:
            page.clean()
            page.window.width = 850
            page.title = f"Addate - {title}"
            page.window.icon = os.path.abspath("assets/icons/icon2.ico")
            page.window.height = 550
            page.theme_mode = ft.ThemeMode.DARK
            page.bgcolor = "#141414"
            page.update()
            page.run_task(centerPage)

            title = Text(value=title, size=44, weight="bold", overflow=ft.TextOverflow.ELLIPSIS)
            genreRatingRow = Row([Text(genres, opacity=0.4, size=12), Text(f"🍿 {rating} {rating_count}", opacity=0.4, size=12)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, offset=(0,-0.6))
            summary = Row(
                [ft.TextField(value=summary, label='Description', expand=1, multiline=True, text_size=15, bgcolor=ft.Colors.GREY_900, border_color=ft.Colors.GREY_800, border_width=2, label_style=ft.TextStyle(color=ft.Colors.WHITE_70), read_only=True)], expand=1, vertical_alignment=ft.MainAxisAlignment.START
            )
            if release == 'No release date found.':
                release = Text(release)
            else:
                releaseSize = {"January": 21, "February": 20, "March": 24, "April": 26, "May": 28, "June": 27, "July": 28, "August": 23, "September": 19, "October": 21, "November": 19, "December": 19}
                release = Text(release, size=releaseSize[release.split(" ")[1]], weight='bold')
            
            if len(title.value) <=27:
                title.size = 44
            else:
                title.size = page.window.width/(len(title.value)*0.71)

            page.update()

            page.add(
                Row(
                    Container(
                        content=ft.Image(backdrop, fit=ft.BoxFit.FIT_WIDTH), bgcolor=ft.Colors.RED, expand=1, on_click=lambda: page.run_task(launchurl, backdrop)
                    ), expand=1
                ),
                Row(
                    [
                        Column(
                            [
                                Container(content=ft.Image(cover), on_click=lambda: page.run_task(launchurl, cover), border=ft.Border.all(2, ft.Colors.WHITE_60)),
                                Container(release, on_click=lambda: page.run_task(launchurl, f"https://www.google.com/search?q={title.value} release date")),
                                Row([Button(content=Text("Fill"), expand=1, height=35, on_click=lambda: (addHome(), fill(title.value, release.value.split(" "), uniID, cover)), autofocus=True, icon=ft.Icons.NOTE_ADD, style=ft.ButtonStyle(
                                    bgcolor=ft.Colors.RED_700,
                                    shape=ft.RoundedRectangleBorder(radius=5),
                                    mouse_cursor=ft.MouseCursor.CLICK,
                                    color=ft.Colors.WHITE
                                ))]),
                                Row([Button(content=Text("Cancel"), expand=1, height=35, on_click=lambda: (addHome(), page.run_task(name.focus)), style=ft.ButtonStyle(
                                    bgcolor=ft.Colors.TRANSPARENT,
                                    shape=ft.RoundedRectangleBorder(radius=5),
                                    mouse_cursor=ft.MouseCursor.CLICK,
                                    color=ft.Colors.WHITE,
                                    side=ft.BorderSide(1, color=ft.Colors.RED_700)
                                ))])
                            ], spacing=6, horizontal_alignment=ft.MainAxisAlignment.CENTER, expand=2, margin=ft.Margin(top=-400), alignment=ft.MainAxisAlignment.END
                        ),
                        Column(
                            [Container(title, on_click=lambda: page.run_task(launchurl, f"https://www.google.com/search?q={title.value}")), genreRatingRow, summary], expand=7
                        )
                    ], expand=1
                )
            )
            page.update()

        else:
            page.clean()
            page.title = f"Addate - {title}"
            page.window.icon = os.path.abspath("assets/icons/icon2.ico")
            page.theme_mode = ft.ThemeMode.DARK
            page.bgcolor = "#141414"
            page.update()

            title = Text(value=title, weight="bold", text_align=ft.TextAlign.CENTER, overflow=ft.TextOverflow.ELLIPSIS)
            genreRow = Text(genres, opacity=0.4, size=12, offset=ft.Offset(0,-0.5))
            RatingRow = Text(f"🍿 {rating} {rating_count}", opacity=0.4, size=12, margin=ft.Margin.only(bottom=20))
            summary = Row(
                [ft.TextField(value=summary, label='Description', expand=1, margin=ft.Margin.only(bottom=15), multiline=True, text_size=15, bgcolor=ft.Colors.GREY_900, border_color=ft.Colors.GREY_800, border_width=2, label_style=ft.TextStyle(color=ft.Colors.WHITE_70), read_only=True)], expand=1, vertical_alignment=ft.MainAxisAlignment.START
            )
            releaseSize = {"January": 21, "February": 20, "March": 24, "April": 26, "May": 28, "June": 27, "July": 28, "August": 23, "September": 19, "October": 21, "November": 19, "December": 19}
            release = Text(release, size=releaseSize[release.split(" ")[1]], weight='bold')

            if len(title.value) <=19:
                title.size = 38
            else:
                title.size = page.window.width/(len(title.value)*0.8)

            page.add(
                Row(
                    Container(
                        content=ft.Image(backdrop, fit=ft.BoxFit.FIT_WIDTH), bgcolor=ft.Colors.RED, expand=1, on_click=lambda: page.run_task(launchurl, backdrop)
                    ), margin=ft.Margin.only(top=45)
                ),
                Row(
                    [
                        Container(ft.Image(cover, expand=2), on_click=lambda: page.run_task(launchurl, cover)),
                        Column([
                            Container(Row(release, expand=1, alignment=ft.MainAxisAlignment.CENTER), on_click=lambda: page.run_task(launchurl, f"https://www.google.com/search?q={title.value} release date"), expand=1),
                            Column([
                                Row([Button(content=Text("Fill"), expand=1, height=35, on_click=lambda: (addHome(), fill(title.value, release.value.split(" "), uniID, cover), page.run_task(vibrate)), autofocus=True, icon=ft.Icons.NOTE_ADD, style=ft.ButtonStyle(
                                    bgcolor=ft.Colors.RED_700,
                                    shape=ft.RoundedRectangleBorder(radius=5),
                                    mouse_cursor=ft.MouseCursor.CLICK,
                                    color=ft.Colors.WHITE
                                ))]),
                                Row([Button(content=Text("Cancel"), expand=1, height=35, on_click=lambda: (addHome(), page.run_task(vibrate)), style=ft.ButtonStyle(
                                    bgcolor=ft.Colors.TRANSPARENT,
                                    shape=ft.RoundedRectangleBorder(radius=5),
                                    mouse_cursor=ft.MouseCursor.CLICK,
                                    color=ft.Colors.WHITE,
                                    side=ft.BorderSide(1, color=ft.Colors.RED_700)
                                ))])
                            ])
                        ], expand=3, alignment=ft.MainAxisAlignment.END, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
                    ], expand=1
                ),
                Column(
                    [
                        Container(title, on_click=lambda: page.run_task(launchurl, f"https://www.google.com/search?q={title.value}")),
                        genreRow,
                        summary,
                        RatingRow
                    ],
                    expand=2, alignment=ft.MainAxisAlignment.START, horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            )
            page.update()

    def searchGame(game_name, client_id=CLIENT_ID, e=None):
        """Queries IGDB for top 3 matches with specific detailed fields."""
        url = 'https://api.igdb.com/v4/games'
        headers = {
            'Client-ID': client_id,
            'Authorization': f'Bearer {token}',
            'Accept': 'application/json'
        }
        
        # Our specific APICalypse query
        query = f'''
            search "{game_name}"; 
            fields name, genres.name, summary, first_release_date, total_rating, total_rating_count, cover.url, screenshots.url; 
            limit 50;
        '''
        
        response = requests.post(url, headers=headers, data=query)
        response.raise_for_status()
        results = response.json()

        sorted_results = sorted(
            results, 
            key=lambda x: x.get('total_rating_count', 0) + x.get('follows', 0), 
            reverse=True
        )
        # sorted_results = sorted_results[:3]
        # (datetime.datetime.fromtimestamp(x['first_release_date'])).strftime('%d %B %Y').split(" ")[2]
        try:
            int(e)
            if len(str(e))!=4: raise
            

            filtered_results = []
            for x in sorted_results:
                try:
                    if int((datetime.datetime.fromtimestamp(x['first_release_date'])).strftime('%d %B %Y').split(" ")[2]) == int(e):
                        filtered_results.append(x)
                except:
                    pass
            
            sorted_results = filtered_results
        except Exception as E:
            pass

        try:
            res1.content=Text(sorted_results[0]['name'])
            res1.disabled = False
            name1 = sorted_results[0]['name']
            try:
                release1 = (datetime.datetime.fromtimestamp(sorted_results[0]['first_release_date'])).strftime('%d %B %Y')
            except:
                release1 = "No release date found."
            try:
                rating1 = str(round(sorted_results[0]['total_rating'], 1)) + "%"
            except:
                rating1 = ""
            try:
                rating_count1 = "(" + str(sorted_results[0]['total_rating_count']) + " reviews)"
            except:
                rating_count1 = ''
            try:
                poster1 = str('http:' + sorted_results[0]['cover']['url']).replace('t_thumb', 't_1080p')
            except:
                poster1 = 'assets/NoPoster.png'
            try:
                backdrop1 = str('http:' + sorted_results[0]['screenshots'][0]['url']).replace('t_thumb', 't_1080p')
            except:
                backdrop1 = 'assets/NoBackdrop.png'
            try:
                summary1 = sorted_results[0]['summary']
            except:
                summary1 = 'No summary found.'
            try:
                genres1 = (" · ".join(x['name'] for x in sorted_results[0]['genres']))
            except:
                genres1 = 'No genres found.'
            res1.on_click = lambda: open_res(name1, release1, rating1, rating_count1, poster1, backdrop1, summary1, genres1, sorted_results[0]['id'])
        except:
            res1.content=Text()
            res1.disabled = True
        try:
            res2.content=Text(sorted_results[1]['name'])
            res2.disabled = False
            name2 = sorted_results[1]['name']
            try:
                release2 = (datetime.datetime.fromtimestamp(sorted_results[1]['first_release_date'])).strftime('%d %B %Y')
            except:
                release2 = "No release date found."
            try:
                rating2 = str(round(sorted_results[1]['total_rating'], 1)) + "%"
            except:
                rating2 = ""
            try:
                rating_count2 = "(" + str(sorted_results[1]['total_rating_count']) + " reviews)"
            except:
                rating_count2 = ''
            try:
                poster2 = str('http:' + sorted_results[1]['cover']['url']).replace('t_thumb', 't_1080p')
            except:
                poster2 = 'assets/NoPoster.png'
            try:
                backdrop2 = str('http:' + sorted_results[1]['screenshots'][0]['url']).replace('t_thumb', 't_1080p')
            except:
                backdrop2 = 'assets/NoBackdrop.png'
            try:
                summary2 = sorted_results[1]['summary']
            except:
                summary2 = 'No summary found.'
            try:
                genres2 = (" · ".join(x['name'] for x in sorted_results[1]['genres']))
            except:
                genres2 = 'No genres found.'
            res2.on_click = lambda: open_res(name2, release2, rating2, rating_count2, poster2, backdrop2, summary2, genres2, sorted_results[1]['id'])
        except:
            res2.content=Text()
            res2.disabled = True
        try:
            res3.content=Text(sorted_results[2]['name'])
            res3.disabled = False
            name3 = sorted_results[2]['name']
            try:
                release3 = (datetime.datetime.fromtimestamp(sorted_results[2]['first_release_date'])).strftime('%d %B %Y')
            except:
                release3 = "No release date found."
            try:
                rating3 = str(round(sorted_results[2]['total_rating'], 1)) + "%"
            except:
                rating3 = ""
            try:
                rating_count3 = "(" + str(sorted_results[2]['total_rating_count']) + " reviews)"
            except:
                rating_count3 = ''
            try:
                poster3 = str('http:' + sorted_results[2]['cover']['url']).replace('t_thumb', 't_1080p')
            except:
                poster3 = 'assets/NoPoster.png'
            try:
                backdrop3 = str('http:' + sorted_results[2]['screenshots'][0]['url']).replace('t_thumb', 't_1080p')
            except:
                backdrop3 = 'assets/NoBackdrop.png'
            try:
                summary3 = sorted_results[2]['summary']
            except:
                summary3 = 'No summary found.'
            try:
                genres3 = (" · ".join(x['name'] for x in sorted_results[2]['genres']))
            except:
                genres3 = 'No genres found.'
            res3.on_click = lambda: open_res(name3, release3, rating3, rating_count3, poster3, backdrop3, summary3, genres3, sorted_results[2]['id'])
        except:
            res3.content=Text()
            res3.disabled = True
        page.update()

    async def validateStatus(e: IconButton, status):
        if status == 'connected':
            e.icon = ft.Icons.CHECK_BOX
            page.update()
        else:
            e.icon = ft.Icons.SIGNAL_WIFI_STATUSBAR_CONNECTED_NO_INTERNET_4
            await hf.vibrate()
            print(status)
            page.update()

    async def set_game():
        await hf.vibrate()
        game.icon = ft.Icons.INDETERMINATE_CHECK_BOX
        movie.icon = ft.Icons.CHECK_BOX_OUTLINE_BLANK
        page.update() 
        global reg
        reg = None
        
        global searchType
        searchType = "game"
        def fetch_twitch_token():
            try:
                auth_url = 'https://id.twitch.tv/oauth2/token'
                params = {
                    'client_id': CLIENT_ID,
                    'client_secret': CLIENT_SECRET,
                    'grant_type': 'client_credentials'
                }
                
                response = requests.post(auth_url, params=params)
                response.raise_for_status() 
                
                global token
                token = response.json()['access_token']
                page.run_task(validateStatus, game, 'connected')
            except Exception as E:
                page.run_task(validateStatus, game, E)

        threading.Thread(target=fetch_twitch_token, daemon=True).start()
        await name.focus()

    async def set_movie():
        await hf.vibrate()
        movie.icon = ft.Icons.INDETERMINATE_CHECK_BOX
        game.icon = ft.Icons.CHECK_BOX_OUTLINE_BLANK
        page.update()
        global reg
        reg = None

        global searchType
        searchType = "movie"

        def fetch_tmdb():
            try:
                tmdb = TMDb()
                tmdb.api_key = '6ada7b9f362d1393dd0503a0fb406a0f'
                tmdb.language = 'en'
                tmdb.debug = True
                Movie().search('test')
                page.run_task(validateStatus, movie, 'connected')
            except Exception as E:
                page.run_task(validateStatus, movie, E)

        threading.Thread(target=fetch_tmdb, daemon=True).start()
        await name.focus()

    def searchMovie(e=None):
        movie = Movie()
        
        sorted_results = movie.search(name.value)
        
        try:
            int(e)
            if len(str(e))!=4: raise

            filtered_results = []
            for x in sorted_results:
                try:
                    if int(x.release_date.split("-")[0]) == int(e):
                        filtered_results.append(x)
                except:
                    pass
            
            sorted_results = filtered_results
        except Exception as e:
            pass

        try:
            res1.content=Text(f"{sorted_results[0].title} ({str(sorted_results[0].release_date).split("-")[0]})")
            res1.disabled = False
            name1 = sorted_results[0].title
            try:
                releaseDateTemp = sorted_results[0].release_date
                year, month, date = releaseDateTemp.split("-")
                release1 = f"{date} {monthConverter[month]} {year}"
            except:
                release1 = "No release date found."
            if sorted_results[0].vote_count == 0:
                rating1 = ""
                rating_count1 = ''
            else:
                rating1 = str(round(sorted_results[0].vote_average*10, 1)) + "%"
                rating_count1 = "(" + str(sorted_results[0].vote_count) + " reviews)"
            try:
                poster1 = str('https://image.tmdb.org/t/p/original' + sorted_results[0].poster_path)
            except:
                poster1 = 'assets/NoPoster.png'
            try:
                backdrop1 = str('https://image.tmdb.org/t/p/original' + sorted_results[0].backdrop_path)
            except:
                backdrop1 = 'assets/NoBackdrop.png'
            try:
                summary1 = sorted_results[0].overview
            except:
                summary1 = 'No summary found.'
            try:
                genres1 = (" · ".join([tmdbGenres[i] for i in sorted_results[0].genre_ids]))
            except:
                genres1 = 'No genres found.'
            res1.on_click = lambda: open_res(name1, release1, rating1, rating_count1, poster1, backdrop1, summary1, genres1, sorted_results[0].id)
        except Exception as e:
            res1.content=Text("")
            res1.disabled = True
            page.update()
        try:
            res2.content=Text(f"{sorted_results[1].title} ({str(sorted_results[1].release_date).split("-")[0]})")
            res2.disabled = False
            name2 = sorted_results[1].title
            try:
                releaseDateTemp = sorted_results[1].release_date
                year, month, date = releaseDateTemp.split("-")
                release2 = f"{date} {monthConverter[month]} {year}"
            except:
                release2 = "No release date found."
            if sorted_results[1].vote_count == 0:
                rating2 = ""
                rating_count2 = ''
            else:
                rating2 = str(round(sorted_results[1].vote_average*10, 1)) + "%"
                rating_count2 = "(" + str(sorted_results[1].vote_count) + " reviews)"
            try:
                poster2 = str('https://image.tmdb.org/t/p/original' + sorted_results[1].poster_path)
            except:
                poster2 = 'assets/NoPoster.png'
            try:
                backdrop2 = str('https://image.tmdb.org/t/p/original' + sorted_results[1].backdrop_path)
            except:
                backdrop2 = 'assets/NoBackdrop.png'
            try:
                summary2 = sorted_results[1].overview
            except:
                summary2 = 'No summary found.'
            try:
                genres2 = (" · ".join([tmdbGenres[i] for i in sorted_results[1].genre_ids]))
            except:
                genres2 = 'No genres found.'
            res2.on_click = lambda: open_res(name2, release2, rating2, rating_count2, poster2, backdrop2, summary2, genres2, sorted_results[1].id)
        except Exception as e:
            res2.content=Text("")
            res2.disabled = True
        try:
            res3.content=Text(f"{sorted_results[2].title} ({str(sorted_results[2].release_date).split("-")[0]})")
            res3.disabled = False
            name3 = sorted_results[2].title
            try:
                releaseDateTemp = sorted_results[2].release_date
                year, month, date = releaseDateTemp.split("-")
                release3 = f"{date} {monthConverter[month]} {year}"
            except:
                release3 = "No release date found."
            if sorted_results[2].vote_count == 0:
                rating3 = ""
                rating_count3 = ''
            else:
                rating3 = str(round(sorted_results[2].vote_average*10, 1)) + "%"
                rating_count3 = "(" + str(sorted_results[2].vote_count) + " reviews)"
            try:
                poster3 = str('https://image.tmdb.org/t/p/original' + sorted_results[2].poster_path)
            except:
                poster3 = 'assets/NoPoster.png'
            try:
                backdrop3 = str('https://image.tmdb.org/t/p/original' + sorted_results[2].backdrop_path)
            except:
                backdrop3 = 'assets/NoBackdrop.png'
            try:
                summary3 = sorted_results[2].overview
            except:
                summary3 = 'No summary found.'
            try:
                genres3 = (" · ".join([tmdbGenres[i] for i in sorted_results[2].genre_ids]))
            except:
                genres3 = 'No genres found.'
            res3.on_click = lambda: open_res(name3, release3, rating3, rating_count3, poster3, backdrop3, summary3, genres3, sorted_results[2].id)
        except Exception as e:
            res3.content=Text("")
            res3.disabled = True
        page.update()


    async def search(e):
        await asyncio.sleep(0.2) 

        if name.value == '':
            res1.content=Text()
            res2.content=Text()
            res3.content=Text()
            res1.disabled = True
            res2.disabled = True
            res3.disabled = True
            page.update()
        elif searchType == 'game':
            searchGame(name.value)
        elif searchType == 'movie':
            searchMovie()
        else:
            pass
    debounce_task = None
    async def handle_text_change(e):
        global reg
        reg = None
        global cov
        cov = 'assets/NoPoster.png'
        nonlocal debounce_task
        if searchType != None:
            res2.content = Text("Loading...")
            res1.content = Text()
            res3.content = Text()
        if debounce_task:
            debounce_task.cancel()
        debounce_task = asyncio.create_task(search(e))
   
    async def filter():
        async def setfilter(storage, year):
            try: 
                int(year)
                name.value = storage
                name.label = "Name"
                name.on_change = handle_text_change
                filt.icon = ft.Icons.FILTER_LIST
                filt.icon_color = None
                filt.bgcolor = ft.Colors.GREY_900
                filt.on_click = lambda: page.run_task(filter)
                page.update()

                if len(year) == 4:
                    """MAIN CODE"""
                    if searchType == 'game':
                        searchGame(name.value, e=int(year))
                    elif searchType == 'movie':
                        searchMovie(int(year))
                else:
                    raise
            except:
                if page.platform == ft.PagePlatform.ANDROID: page.run_task(vibrateError)
                title.value = 'Inaccurate Date'
                title.color = ft.Colors.RED_ACCENT
                page.update()
                await asyncio.sleep(2)
                title.value = 'Add a New Date'
                title.color = None
                page.update()

        res1.content = Text()
        res1.disabled = True
        res2.content = Text()
        res2.disabled = True
        res3.content = Text()
        res3.disabled = True
        storage = name.value
        name.value = ''
        name.on_change = None
        name.label = 'Enter an year to filter by:'
        filt.icon = ft.Icons.CHECK
        filt.icon_color = ft.Colors.WHITE
        filt.bgcolor = ft.Colors.LIGHT_GREEN_ACCENT
        filt.on_click = lambda: page.run_task(setfilter, storage, name.value)
        await name.focus()
        page.update()

    # FUNCTIONS --------------------------------------

    title = Text("Add a New Date", weight='bold', size=35, opacity=0.9, text_align='center', expand=1)

    movies = IconButton(icon=ft.Icons.MOVIE, bgcolor=ft.Colors.RED_700, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK), on_click=open_list)
    settings = IconButton(icon=ft.Icons.SETTINGS, bgcolor=ft.Colors.RED_700, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=5), mouse_cursor=ft.MouseCursor.CLICK))

    game = Button(content=Text("Games", size=17, color=ft.Colors.WHITE), icon=ft.Icons.CHECK_BOX_OUTLINE_BLANK, icon_color=ft.Colors.WHITE, width=page.width/2.75, height=42, autofocus=True, style=ft.ButtonStyle(
        bgcolor=ft.Colors.RED_700,
        shape=ft.RoundedRectangleBorder(radius=10),
        mouse_cursor=ft.MouseCursor.CLICK
    ), on_click=set_game)
    movie = Button(content=Text("Movies", size=17, color=ft.Colors.WHITE), icon=ft.Icons.CHECK_BOX_OUTLINE_BLANK, icon_color=ft.Colors.WHITE, width=page.width/2.75, height=42, style=ft.ButtonStyle(
        bgcolor=ft.Colors.RED_700,
        shape=ft.RoundedRectangleBorder(radius=10),
        mouse_cursor=ft.MouseCursor.CLICK
    ), on_click=set_movie)

    async def skipFocus():
        await res1.focus()
    name = TextField(label="Name", bgcolor=ft.Colors.GREY_900, width=((page.width/2.75)*2 + 20)-108, border_color=ft.Colors.GREY_800, border_width=2, focused_border_color=ft.Colors.GREY_700, label_style=ft.TextStyle(color=ft.Colors.WHITE_70), height=50, on_change=handle_text_change, on_click=vibrate)
    refresh = IconButton(icon=ft.Icons.REFRESH_OUTLINED, height=50, width=50,style=ft.ButtonStyle(
        bgcolor=ft.Colors.GREY_900,
        shape=ft.RoundedRectangleBorder(radius=5),
        mouse_cursor=ft.MouseCursor.CLICK
    ), on_click=search, on_focus=skipFocus)
    filt = IconButton(icon=ft.Icons.FILTER_LIST, height=50, width=50, style=ft.ButtonStyle(
        bgcolor=ft.Colors.GREY_900,
        shape=ft.RoundedRectangleBorder(radius=5),
        mouse_cursor=ft.MouseCursor.CLICK
    ), on_click=filter)


    async def show_result():
        await hf.vibrate()
    res1 = ft.TextButton(content=Text(), expand=1, style=ft.ButtonStyle(
        color=ft.Colors.WHITE_70, mouse_cursor=ft.MouseCursor.CLICK
    ), on_click=show_result, disabled=True)
    res2 = ft.TextButton(content=Text(), expand=1, style=ft.ButtonStyle(
        color=ft.Colors.WHITE_70, mouse_cursor=ft.MouseCursor.CLICK
    ), on_click=show_result, disabled=True)
    res3 = ft.TextButton(content=Text(), expand=1, style=ft.ButtonStyle(
        color=ft.Colors.WHITE_70, mouse_cursor=ft.MouseCursor.CLICK
    ), on_click=show_result, disabled=True)


    date = TextField(label="Date", bgcolor=ft.Colors.GREY_900, width=(((page.width/2.75)*2 + 20)/3)-24, border_color=ft.Colors.GREY_800, border_width=2, focused_border_color=ft.Colors.GREY_700, label_style=ft.TextStyle(color=ft.Colors.WHITE_70), height=50, on_click=vibrate)
    month = ft.DropdownM2(label="Month", bgcolor=ft.Colors.GREY_900, width=(((page.width/2.75)*2 + 20)/3)+27, border_color=ft.Colors.GREY_800, border_width=2, focused_border_color=ft.Colors.GREY_700, label_style=ft.TextStyle(color=ft.Colors.WHITE_70), height=50, options=[
        ft.DropdownOption(key="January"),
        ft.DropdownOption(key="February"),
        ft.DropdownOption(key="March"),
        ft.DropdownOption(key="April"),
        ft.DropdownOption(key="May"),
        ft.DropdownOption(key="June"),
        ft.DropdownOption(key="July"),
        ft.DropdownOption(key="August"),
        ft.DropdownOption(key="September"),
        ft.DropdownOption(key="October"),
        ft.DropdownOption(key="November"),
        ft.DropdownOption(key="December"),
    ], on_click=vibrate)
    year = TextField(label="Year", bgcolor=ft.Colors.GREY_900, width=(((page.width/2.75)*2 + 20)/3)-24, border_color=ft.Colors.GREY_800, border_width=2, focused_border_color=ft.Colors.GREY_700, label_style=ft.TextStyle(color=ft.Colors.WHITE_70), height=50, on_click=vibrate)

    def handle_movie_hover(e: ft.Control):
        if e.data == True:
            addmovie.bgcolor = ft.Colors.RED_700
            addtext.opacity = 1
        elif e.data == False:
            addmovie.bgcolor = ft.Colors.TRANSPARENT
            addtext.opacity = .9
    addtext = Text("Add", size=22, weight=ft.FontWeight.W_900, opacity=.9)
    addmovie = Container(
        content=ft.Row(
            [
                ft.Image(src='assets/icons/icon2.png', height=36),
                addtext
            ], spacing=20, alignment=ft.MainAxisAlignment.CENTER
        ), border=ft.Border.all(2, ft.Colors.RED_600), border_radius=8, width=page.width/2.5, height=55, on_hover=handle_movie_hover, on_click=lambda: page.run_task(addentry, name.value, f"{date.value} {month.value} {year.value}", reg, cov)
    )

    def addHome():
        page.clean()
        page.title = "Addate"
        page.window.icon = os.path.abspath("assets/icons/icon2.ico")
        page.window.alignment = ft.Alignment.CENTER
        page.window.width = 550
        page.window.height = 550
        page.theme_mode = ft.ThemeMode.DARK
        page.bgcolor = "#141414"
        page.scroll = None
        page.bottom_appbar = None
        page.update()
        if page.platform == ft.PagePlatform.ANDROID:
            page.add(
                Row(
                    [movies], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, offset=ft.Offset(0,1)
                ),
                Row(
                    [title], expand=1, margin=ft.Margin.only(bottom=25), offset=ft.Offset(0,0.35)
                ),
            )
        else:
            page.run_task(centerPage)
            page.add(
                Row(
                    [movies], alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                Row(
                    [title], expand=1, margin=ft.Margin.only(bottom=25)
                ),
            )

        page.add(
            Row(
                [game, movie], alignment=ft.MainAxisAlignment.CENTER, spacing=20, margin=ft.Margin.only(bottom=8)
            ),
            Row(
                [name, refresh, filt], alignment=ft.MainAxisAlignment.CENTER, spacing=4
            ),
            Row(
                [res1, res2, res3], spacing=2
            ),
            Row(
                [date, month, year], alignment=ft.MainAxisAlignment.CENTER
            )
        )

        if page.platform == ft.PagePlatform.ANDROID:
            page.add(
                Row(
                    [addmovie], alignment=ft.MainAxisAlignment.CENTER, expand=1, offset=ft.Offset(0, -0.2)
                )
            )
        else:
            page.add(
                Row(
                    [addmovie], alignment=ft.MainAxisAlignment.CENTER, expand=1
                )
            )
        page.update()
    addHome()

    rows = []
    releasing = []
    released = []
    with open('assets/watchlist.csv', 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            rows.append(row)
    for row in rows:
        today = datetime.date.today()
        releaseDate = row[3].split(" ")
        releaseDate = datetime.date(int(releaseDate[2]), int(monthConverterInv[releaseDate[1]]), int(releaseDate[0]))
        diff = relativedelta(releaseDate, today)
        if diff.years == 0 and diff.months == 0:
            if diff.days <= 7 and diff.days > 0:
                releasing.append(row[2])
            elif diff.days >= -7 and diff.days <=0:
                released.append(row[2])
    
    async def handle_snack_releasing():
        if releasing != []:
            releasingSnack = ft.SnackBar(
                content=Text(', '.join(releasing) + " will release this week!", color=ft.Colors.WHITE),
                action='Dismiss',
                bgcolor=ft.Colors.with_opacity(0.85, ft.Colors.BLACK)
            )
            page.overlay.append(releasingSnack)
            await asyncio.sleep(1)
            releasingSnack.open = True
            page.update()

    async def handle_snack_released():
        if released != []:
            releasedSnack = ft.SnackBar(
                content=Text(', '.join(released) + " released this week!", color=ft.Colors.WHITE),
                action='Dismiss',
                on_action=handle_snack_releasing,
                bgcolor=ft.Colors.with_opacity(0.85, ft.Colors.BLACK)
            )
            page.overlay.append(releasedSnack)
            await asyncio.sleep(2)
            releasedSnack.open = True
            page.update()
        else:
            await handle_snack_releasing()
    page.run_task(handle_snack_released)

    # startup_folder = os.path.join(
    #     os.getenv('APPDATA'), 
    #     r'Microsoft\Windows\Start Menu\Programs\Startup'
    # )
    # shortcut_path = os.path.join(startup_folder, "Addate.lnk")
    # if not os.path.exists(shortcut_path):
    #     add_to_startup()

if __name__ == "__main__":
    # parser = argparse.ArgumentParser(description="Main Application")
    # parser.add_argument('--startup', action='store_true', help='Runs the startup-only logic')
    # args = parser.parse_args()

    # if args.startup:
    #     rows = []
    #     show = []
    #     with open('assets/watchlist.csv', 'r') as file:
    #         reader = csv.reader(file)
    #         for row in reader:
    #             rows.append(row)
    #     for row in rows:
    #         today = datetime.date.today()
    #         releaseDate = row[3].split(" ")
    #         releaseDate = datetime.date(int(releaseDate[2]), int(monthConverterInv[releaseDate[1]]), int(releaseDate[0]))
    #         diff = relativedelta(releaseDate, today)
    #         if diff.years == 0 and diff.months == 0:
    #             if diff.days == 1:
    #                 row.append('Tomorrow')
    #                 row.append(ft.Colors.LIGHT_GREEN_ACCENT)
    #                 show.append(row)
    #             elif diff.days == 0:
    #                 row.append('Today')
    #                 row.append(ft.Colors.ORANGE_ACCENT)
    #                 show.append(row)
    #             elif diff.days == -1:
    #                 row.append('Yesterday')
    #                 row.append(ft.Colors.RED_ACCENT)
    #                 show.append(row)
    #     if show:
    #         ft.run(notifyWindows)
    # else:
    #     ft.run(main)

    ft.run(main)