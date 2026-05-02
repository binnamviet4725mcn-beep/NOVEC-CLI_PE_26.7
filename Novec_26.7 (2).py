import colorama
import difflib
import datetime
import questionary # type: ignore
import qrcode
import pyautogui # type: ignore
import numpy as np
import cv2 # type: ignore
import pytesseract # type: ignore
import pkg_resources# type: ignore
from deep_translator import GoogleTranslator
from sklearn.linear_model import LinearRegression
from colorama import Fore, Style, init
import math
from rich import box
from rich.align import Align
import ctypes
from bs4 import BeautifulSoup # type: ignore
from ctypes import wintypes
import winreg
import pywinstyles # type: ignore
import ctypes
import feedparser # type: ignore
from PIL import Image
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import base64
import asyncio
import zipfile
import pyaudio
import wave
import datetime
import webbrowser
import platform
from rich.progress import Progress, SpinnerColumn, TextColumn
import os
from rich.live import Live
from rich.layout import Layout
import plotext as plt # type: ignore
import calendar
import tkinter as tk
import time
from rich.progress import track
from rich.console import Group
from rich.columns import Columns
from rich.panel import Panel
from datetime import datetime
import sys
from tkinter import filedialog
import threading
import requests
import random
from tkinter import colorchooser, ttk
import tkinter as tk
import winsound
from tkinter import messagebox
import subprocess
import msvcrt
import shutil
from tkinter import scrolledtext
from tkinter import messagebox
from tkinter import filedialog, font, ttk
import tkinter.ttk as ttk
import multiprocessing
from docx import Document
import time
import google.generativeai as genai
import re
import psutil
from gtts import gTTS
import pygame
import pyttsx3
from datetime import datetime
from pydub import AudioSegment
from pydub.playback import play
import pandas as pd # type: ignore
import google.generativeai as genai
from colorama import Fore, Style, Back, init
import json
from google_auth_oauthlib.flow import InstalledAppFlow # type: ignore
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
import googleapiclient.discovery
from rich.console import Console
from rich.panel import Panel
from rich.box import ROUNDED
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.syntax import Syntax
import ctypes
import os
import sys

os.system('')
try:
    engine = pyttsx3.init()
except Exception as e:
    print(f"{Fore.RED}[X] Engine Init Error: {e}{Style.RESET_ALL}")
    engine = None

SHORTCUT_FILE = "novec_apps.json"    
pygame.mixer.init()
console = Console()
init(autoreset=True)
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id) 
engine.setProperty('rate', 145)
CRED_FILE = "credentials.json"
ver = '26.7'
now = time.strftime(" %d/%m/%Y  %H:%M:%S")
os_name = platform.system()
os_version = platform.release()
now2 = time.strftime(" ngày%d - tháng%m -  năm%Y [%H:%M:%S]")
g = ("-- GMT+7")
AudioSegment.converter = "ffmpeg.exe"
AudioSegment.ffprobe = "ffprobe.exe"






genai.configure(api_key="AIzaSyCF6NEP-B-JlMKwRXmX_KMUf7UiXZxPH4Q")
model = genai.GenerativeModel('gemini-3-flash-preview')
is_loading = False # Biến toàn cục để điều khiển luồng
CONFIG_FILE = "novec_config.json"
TOKEN_FILE = "token.json"
SCOPES = ['https://www.googleapis.com/auth/userinfo.profile', 'openid']

def save_user_config(user_name):
    with open(CONFIG_FILE, "w") as f:
        json.dump({"last_user": user_name, "use_google": True}, f)

def get_user_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return None

import zipfile
import os


    
def takai1():
    import os
    import time
    import msvcrt
    import random
    from colorama import init, Fore

    # Khởi tạo colorama tự động reset màu
    init(autoreset=True)

    def show_intro():
        W = Fore.WHITE
        G = Fore.GREEN
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Vẽ ASCII Art Logo chuyên nghiệp, sắc nét hơn
        logo = f"""{G}
    ████████╗ █████╗ ██╗  ██╗ █████╗ ██╗        ██████╗     ██║    
    ╚══██╔══╝██╔══██╗██║ ██╔╝██╔══██╗██║            ██║   ████║
       ██║   ███████║█████╔╝ ███████║██║        ██████║     ██║   
       ██║   ██╔══██║██╔═██╗ ██╔══██║██║            ██║     ██║
       ██║   ██║  ██║██║  ██╗██║  ██║██║        ██████║     ██║ 
       ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝        ╚═════╝     ╚═╝
         {W}U N D E R C O V E R{W}
        """
        print(logo)
        
        # Cốt truyện bằng tiếng Anh
        story =[
            "Year 2030. The city of TAKAI is consumed by the shadows of high-tech crime.",
            "The REX syndicate has taken full control of the Sector 4 slums.",
            f"You are Huy (🕵️{W}) - an undercover agent for the TAKAI Police Department.",
            f"Mission: Infiltrate, evade enemy fire, and neutralize {G}11{W} REX thugs ({G}E{W}).",
            "",
            f"{G}[ CONTROLS ]{W}",
            f" - Use {G}W, A, S, D{W} to navigate through the buildings ({W}#{W}).",
            f" - Press {G}SPACE{W} to fire your stun gun (bullet {G}*{W} travels in your last moving direction).",
            f" - Dodge enemy bullets ({G}o{W}). You only have {G}4 HP{W}."
        ]
        
        # Xóa bộ đệm phím (tránh việc người chơi lỡ bấm dồn phím trước đó)
        while msvcrt.kbhit():
            msvcrt.getch()
            
        for line in story:
            if line == "":
                print("")
                continue
                
            print(line)
            # Chờ người chơi bấm phím bất kỳ để hiện dòng tiếp theo
            msvcrt.getch()
            
        print(f"\n{G}>>> PRESS ANY KEY TO START THE OPERATION <<<{W}")
        
        # Đợi người chơi bấm phím bắt đầu (có xóa đệm phím thừa)
        while msvcrt.kbhit():
            msvcrt.getch()
        msvcrt.getch()
        
        # Đếm ngược nhỏ để chuẩn bị (Căn vào giữa màn hình cho đẹp)
        for i in range(3, 0, -1):
            os.system('cls' if os.name == 'nt' else 'clear')
            print(f"\n\n\n{G}                 Operation starts in {i}...{W}")
            time.sleep(0.8)
            
        os.system('cls' if os.name == 'nt' else 'clear')

    class GameState:
        def __init__(self):
            self.hp = 4
            self.score = 0
            self.p_x, self.p_y = 1, 1 
            self.p_dx, self.p_dy = 1, 0
            self.cooldown = 0
            self.enemies =[]
            self.p_bullets =[]
            self.e_bullets =[]
            self.maze_data = self.generate_map()
            
            # Tìm vị trí xuất phát hợp lệ cho người chơi
            for y in range(1, 19):
                for x in range(1, 49):
                    if self.maze_data[y][x] == '.':
                        self.p_x, self.p_y = x, y
                        return

        def generate_map(self):
            # Tạo bản đồ dạng ma trận (Grid) 20x50 thẳng tắp, ô vuông vắn
            maze =[]
            for y in range(20):
                row =[]
                for x in range(50):
                    # Viền ngoài cùng của bản đồ
                    if y == 0 or y == 19 or x == 0 or x == 49:
                        row.append('#')
                    # Tạo các đường phố ngang (rộng 2 ô) và dọc (rộng 3 ô)
                    elif (y % 6 in [4, 5]) or (x % 10 in[7, 8, 9]):
                        row.append('.')
                    # Phần còn lại là các tòa nhà hình chữ nhật
                    else:
                        row.append('#')
                maze.append(row)
            return maze

        def process_input(self):
            moved = False
            shot = False
            while msvcrt.kbhit():
                k = msvcrt.getch()
                # Bỏ qua các byte dư của phím điều hướng (arrow keys)
                if k in[b'\x00', b'\xe0']:
                    msvcrt.getch()
                    continue
                
                k = k.lower()
                
                # Xử lý di chuyển
                if not moved:
                    nx, ny = self.p_x, self.p_y
                    if k == b'w': ny -= 1; self.p_dx, self.p_dy = 0, -1
                    elif k == b's': ny += 1; self.p_dx, self.p_dy = 0, 1
                    elif k == b'a': nx -= 1; self.p_dx, self.p_dy = -1, 0
                    elif k == b'd': nx += 1; self.p_dx, self.p_dy = 1, 0
                    
                    if k in[b'w', b'a', b's', b'd']:
                        if self.maze_data[ny][nx] == '.':
                            self.p_x, self.p_y = nx, ny
                        moved = True
                
                # Xử lý bắn súng (SPACE)
                if k == b' ' and not shot and self.cooldown <= 0:
                    self.p_bullets.append({'x': self.p_x, 'y': self.p_y, 'dx': self.p_dx, 'dy': self.p_dy})
                    self.cooldown = 4 # Giới hạn tốc độ bắn
                    shot = True
                    
            if self.cooldown > 0:
                self.cooldown -= 1

        def update_enemies(self):
            # Sinh kẻ địch ngẫu nhiên nếu trên bản đồ có ít hơn 4 tên
            while len(self.enemies) < 4:
                ex = random.randint(1, 48)
                ey = random.randint(1, 18)
                # Chỉ sinh kẻ địch ở đường đi và cách xa người chơi
                if self.maze_data[ey][ex] == '.' and (abs(ex - self.p_x) + abs(ey - self.p_y) > 12):
                    self.enemies.append({'x': ex, 'y': ey, 'tick': random.randint(0, 3)})
                    
            # Cập nhật hành vi kẻ địch
            for e in self.enemies:
                e['tick'] += 1
                # Địch di chuyển chậm hơn người chơi (4 tick mới đi 1 bước)
                if e['tick'] >= 4: 
                    e['tick'] = 0
                    dirs =[(0, 1), (0, -1), (1, 0), (-1, 0)]
                    random.shuffle(dirs)
                    for dx, dy in dirs:
                        nx, ny = e['x'] + dx, e['y'] + dy
                        if 0 <= ny < 20 and 0 <= nx < 50 and self.maze_data[ny][nx] == '.':
                            e['x'], e['y'] = nx, ny
                            break
                            
                # Tỉ lệ 5% mỗi tick kẻ địch sẽ bắn đạn về phía người chơi
                if random.random() < 0.05: 
                    diff_x = self.p_x - e['x']
                    diff_y = self.p_y - e['y']
                    # Ưu tiên bắn theo trục có khoảng cách xa hơn
                    if abs(diff_x) > abs(diff_y):
                        b_dx = 1 if diff_x > 0 else -1
                        b_dy = 0
                    else:
                        b_dx = 0
                        b_dy = 1 if diff_y > 0 else -1
                    self.e_bullets.append({'x': e['x'], 'y': e['y'], 'dx': b_dx, 'dy': b_dy})

        def update_bullets(self):
            # Xử lý đạn của người chơi (Tốc độ: 2 ô / tick)
            for b in self.p_bullets[:]:
                hit_something = False
                for _ in range(2):
                    b['x'] += b['dx']
                    b['y'] += b['dy']
                    
                    # Chạm tường hoặc ra ngoài bản đồ
                    if not (0 <= b['y'] < 20 and 0 <= b['x'] < 50) or self.maze_data[b['y']][b['x']] == '#':
                        if b in self.p_bullets: self.p_bullets.remove(b)
                        hit_something = True
                        break
                    
                    # Trúng kẻ địch
                    for e in self.enemies[:]:
                        if b['x'] == e['x'] and b['y'] == e['y']:
                            if e in self.enemies: self.enemies.remove(e)
                            self.score += 1
                            if b in self.p_bullets: self.p_bullets.remove(b)
                            hit_something = True
                            break
                    if hit_something:
                        break

            # Xử lý đạn của địch (Tốc độ: 1 ô / tick)
            for b in self.e_bullets[:]:
                b['x'] += b['dx']
                b['y'] += b['dy']
                
                # Chạm tường hoặc ra ngoài bản đồ
                if not (0 <= b['y'] < 20 and 0 <= b['x'] < 50) or self.maze_data[b['y']][b['x']] == '#':
                    if b in self.e_bullets: self.e_bullets.remove(b)
                    continue
                    
                # Trúng người chơi
                if b['x'] == self.p_x and b['y'] == self.p_y:
                    self.hp -= 1
                    if b in self.e_bullets: self.e_bullets.remove(b)

        def draw_map(self):
            W = Fore.WHITE
            G = Fore.GREEN
            
            # Tạo lưới ký tự và lưới màu sắc tương ứng để tối ưu quá trình render
            char_grid = [list(row) for row in self.maze_data]
            color_grid = [[W for _ in range(50)] for _ in range(20)]
            
            # Áp đặt vị trí đạn địch (o)
            for b in self.e_bullets:
                if 0 <= b['y'] < 20 and 0 <= b['x'] < 50:
                    char_grid[b['y']][b['x']] = 'o'
                    color_grid[b['y']][b['x']] = G
                    
            # Áp đặt vị trí đạn người chơi (*)
            for b in self.p_bullets:
                if 0 <= b['y'] < 20 and 0 <= b['x'] < 50:
                    char_grid[b['y']][b['x']] = '*'
                    color_grid[b['y']][b['x']] = G
                    
            # Áp đặt vị trí kẻ địch (E)
            for e in self.enemies:
                char_grid[e['y']][e['x']] = 'E'
                color_grid[e['y']][e['x']] = G
                
            # Áp đặt vị trí người chơi (@)
            char_grid[self.p_y][self.p_x] = '🕵️'
            color_grid[self.p_y][self.p_x] = G
            
            # Ghép thành 1 chuỗi string duy nhất để chống giật (flicker)
            out_lines = [f"{G}[TAKAI 2031] HP: {self.hp}/4 | ENEMIES: {self.score}/11{W}"]
            for y in range(20):
                line_str = ""
                current_color = ""
                for x in range(50):
                    c_color = color_grid[y][x]
                    if c_color != current_color:
                        line_str += c_color
                        current_color = c_color
                    line_str += char_grid[y][x]
                out_lines.append(line_str)
                
            os.system('cls' if os.name == 'nt' else 'clear')
            print("\n".join(out_lines) + W)

    # 1. Gọi hàm hiển thị Intro
    show_intro()
    a = """ 

                                                █    █                     TAKAI CITY 2031
                                                ██████
                                                ██████
                                                ██████             █
                                                ██████            ███
        █          ██████                       ██████     █████ █████                   ████
        ██         ██████        ██       █     ██████     █████ █████  ██               ████
        ███       ███████        █████    ██    ███████    █████ ██████ ███              ████
        ████      ███████        ██████   ███   ███████    █████ ██████ ████             █████
        █████     ███████        ██████   ████  ███████    █████ ██████ █████           ██████
        █████    ██████████████████████   █████ ████████████████ ██████ ███████  █████████████
       ████████████████████████████████████████████████████████████████████████████████████████
      ██████████████████████████████████████████████████████████████████████████████████████████
"""
    # 2. Khởi tạo State của Game
    game = GameState()
    
    # 3. Vòng lặp chính của Game
    while True:
        game.process_input()
        game.update_enemies()
        game.update_bullets()
        game.draw_map()

        if game.hp <= 0:
            print(f"\n{Fore.GREEN}GAME OVER!{Fore.WHITE} Huy has been killed. The city of TAKAI has fallen into the hands of the REX organization.")
            time.sleep(3)
            break
        if game.score >= 11:
            print(f"\n{Fore.GREEN}VICTORY!{Fore.WHITE} The REX gang leader has been apprehended. The city of TAKAI is safe.")
            print(a)
            time.sleep(3)
            break
            
        # Kiểm soát FPS
        time.sleep(0.08)



def klmm():
    console = Console()
    WIDTH = 50
    GROUND_Y = 6
    dino_y = 0
    cactus_x = WIDTH - 5
    score = 0
    speed = 0.1
    is_jumping = False
    jump_height = 3
    gravity = 0
    
    DINO = "▄█▀" 
    CACTUS = "🌵"
    
    def render_frame():
        frame = ""
        for y in range(GROUND_Y + 1):
            line = ""
            for x in range(WIDTH):
                if x == 5 and y == (GROUND_Y - dino_y):
                    line += DINO
                elif x == int(cactus_x) and y == GROUND_Y:
                    line += CACTUS
                elif y == GROUND_Y:
                    line += "═"
                else:
                    line += " "
            frame += line + "\n"
        
        return Panel(
            Align.center(frame),
            title=f"[bold yellow]DINO RUN v1.0[/] | [bold cyan]Score: {score}[/]",
            subtitle="[white]Press SPACE to Jump - Ctrl+C to Exit[/]",
            border_style="white"
        )

    console.clear()
    time.sleep(1)

    try:
        with Live(render_frame(), refresh_per_second=15, screen=True) as live:
            while True:
                if msvcrt.kbhit():
                    key = msvcrt.getch()
                    if key == b' ' and dino_y == 0:
                        is_jumping = True
                        gravity = 1

                if is_jumping:
                    dino_y += gravity
                    if dino_y >= jump_height:
                        gravity = -1
                    if dino_y <= 0:
                        dino_y = 0
                        is_jumping = False

                cactus_x -= 1.5
                if cactus_x < 0:
                    cactus_x = WIDTH - 2
                    score += 10
                    speed = max(0.03, speed - 0.002)
                if 4 <= cactus_x <= 7 and dino_y == 0:
                    score = 0 # Reset điểm ngay lập tức
                    live.update(render_frame()) # Cập nhật màn hình để hiện điểm 0
                    time.sleep(0.5)
                    
                    live.stop()
                    print("GAME OVER !")
                    break
                
                live.update(render_frame())
                time.sleep(speed)

    except KeyboardInterrupt:
        console.clear()
        console.print("[bold cyan]Returning to NOVEC CMD...[/]")


def compress_file_novec(file_path):
    try:
        # Remove quotes if user copy-pasted path with them
        clean_path = file_path.strip().replace('"', '').replace("'", "")
        
        if not os.path.exists(clean_path):
            return f"Error: File '{clean_path}' not found."
        
        # Generate .zip filename
        zip_name = os.path.splitext(clean_path)[0] + ".zip"
        
        with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(clean_path, os.path.basename(clean_path))
        return f"Success: File compressed to {zip_name}"
    except Exception as e:
        return f"Error: {e}"   
def novec_calendar():
    # 1. Lấy thời gian thực từ hệ thống
    now = datetime.now()
    curr_year = now.year
    curr_month = now.month
    curr_day = now.day

    # 2. Thiết lập màu sắc phong cách NOVEC (kế thừa từ Microsoft/Google)
    bg_today = Back.BLUE + Fore.WHITE + Style.BRIGHT # Nền xanh chữ trắng như ảnh Việt gửi
    reset = Style.RESET_ALL
    header_color = Fore.CYAN + Style.BRIGHT
    edge_color = Fore.GREEN

    # 3. Lấy cấu trúc lịch tháng
    # calendar.month(năm, tháng) trả về một chuỗi văn bản bảng lịch
    cal_text = calendar.month(curr_year, curr_month)
    lines = cal_text.splitlines()

    os.system('cls' if os.name == 'nt' else 'clear')
    
    # 4. Vẽ khung cho lịch cho ngầu
    print(edge_color + "╔" + "═" * 22 + "╗")
    print(edge_color + "║" + header_color + f"    {now.strftime('%B %Y'):^14}" + edge_color + "  ║")
    print(edge_color + "╠" + "═" * 22 + "╣")
    print(edge_color + "║ " + Fore.YELLOW + lines[1] + edge_color + " ║") # In dòng Su Mo Tu...
    
    for line in lines[2:]:
        day_str = f" {curr_day} "
        if f" {curr_day} " in f" {line} ":
            highlighted = line.replace(f" {curr_day} ", f"{bg_today}{curr_day:2d}{reset}")
            # Nếu ngày là số có 1 chữ số, cần xử lý khoảng trắng kỹ hơn
            if curr_day < 10:
                highlighted = line.replace(f" {curr_day} ", f" {bg_today}{curr_day}{reset} ")
            
            print(edge_color + "║ " + Fore.BLUE + highlighted.ljust(20) + edge_color + " ║")
        else:
            print(edge_color + "║ " + Fore.WHITE + line.ljust(20) + edge_color + " ║")

    print(edge_color + "╚" + "═" * 22 + "╝")
    print(Fore.LIGHTBLACK_EX + "\n [TIP] Numbers tell a story. Today is your chapter.")
    print(Fore.CYAN + " Press any key to return to NOVEC CMD...")
    import msvcrt
    msvcrt.getch()


def play_music(file_path):
    try:
        clean_path = file_path.strip().replace('"', '').replace("'", "")
        if not os.path.exists(clean_path):
            return f"Error: Music file '{clean_path}' not found."
        
        pygame.mixer.music.load(clean_path)
        pygame.mixer.music.play()
        return f"Playing: {os.path.basename(clean_path)}"
    except Exception as e:
        return f"Error: {e}"

def stop_music():
    if pygame.mixer.music.get_busy():
        pygame.mixer.music.stop()
        return "Music stopped."
    return "No music is currently playing."


def n_ai_gemini():
    global is_loading
    colorama.init(autoreset=True)

    # 1. Định nghĩa Logo (Giữ nguyên chuỗi f-string của Việt)
    gemini_pixel_logo = f"""
        {Fore.BLUE}     ██        {Fore.CYAN} ██████  ███████ ███    ███ ██ ███    ██ ██ 
        {Fore.BLUE}   ██████      {Fore.CYAN}██       ██      ████  ████ ██ ████   ██ ██ 
        {Fore.BLUE}████████████   {Fore.LIGHTCYAN_EX}██   ███ █████   ██ ████ ██ ██ ██ ██  ██ ██ 
        {Fore.BLUE}   ██████      {Fore.MAGENTA}██    ██ ██      ██  ██  ██ ██ ██  ██ ██ ██ 
        {Fore.BLUE}     ██        {Fore.RED} ██████  ███████ ██      ██ ██ ██   ████ ██ 
    """

    # 2. Xóa màn hình trước khi bắt đầu hiệu ứng
    print("\n")

    # 3. QUAN TRỌNG: Dùng .splitlines() để tách thành từng dòng
    # Sau đó in từng DÒNG thay vì từng KÝ TỰ
    for line in gemini_pixel_logo.splitlines():
        if line.strip(): # Bỏ qua các dòng trống nếu có
            print(line)
            sys.stdout.flush() 
            time.sleep(0.12) # Tốc độ rơi từng dòng

    print(Fore.WHITE + "--- NOVEC AI POWERED BY GEMINI ---".center(60))
    print(Fore.WHITE + "Type 'exit' to back to main menu.\n")

    def animate_loading():
        frames = [" ", ".", "..", "..."]
        idx = 0
        while is_loading:
            # \r đưa con trỏ về đầu dòng, \033[K xóa dòng cũ
            sys.stdout.write(f"\r{Fore.CYAN}[...] Gemini is thinking{frames[idx % len(frames)]}\033[K")
            sys.stdout.flush()
            idx += 1
            time.sleep(0.3)
        # Xóa dòng loading khi xong
        sys.stdout.write("\r\033[K")
        sys.stdout.flush()

    while True:
        user_input = input(Fore.YELLOW + "Ask gemini-3-flash: " + Fore.WHITE).strip()
        
        if user_input.lower() in ['exit', 'quit']:
            break
        if not user_input:
            continue

        # --- BẮT ĐẦU HIỆU ỨNG LOADING ---
        is_loading = True
        # Tạo một luồng riêng để chạy hiệu ứng chấm chấm
        t = threading.Thread(target=animate_loading)
        t.start()
        
        try:
            # Luồng chính sẽ thực hiện gọi API
            response = model.generate_content(user_input)
            
            # --- DỪNG HIỆU ỨNG LOADING ---
            is_loading = False
            t.join() # Đợi luồng phụ kết thúc hẳn
            
            # In câu trả lời với hiệu ứng Typewriter
            print(Fore.CYAN + "Gemini AI: ", end="")
            for char in response.text:
                sys.stdout.write(char)
                sys.stdout.flush()
                time.sleep(0.005) # Tăng tốc độ typewriter một chút cho mượt
            print("\n")
            
        except Exception as e:
            is_loading = False
            print(Fore.RED + f"\n[!] Error[221]: {e}")


if getattr(sys, 'frozen', False):
    # Nếu chạy từ file .exe sau khi đóng gói
    base_path = os.path.dirname(sys.executable)
else:
    # Nếu chạy code .py bình thường
    base_path = os.path.dirname(os.path.abspath(__file__))

# 2. Định nghĩa hàm tìm file để dùng cho cả FFmpeg và FFplay
def get_resource_path(relative_path):
    """ Lấy đường dẫn tuyệt đối, tương thích cả khi chạy code .py và file .exe """
    if getattr(sys, 'frozen', False):
        # Nếu là file EXE, lấy thư mục chứa file EXE đó
        base_path = os.path.dirname(sys.executable)
    else:
        # Nếu là code .py, lấy thư mục chứa file .py
        base_path = os.path.dirname(os.path.abspath(__file__))
    
    return os.path.join(base_path, relative_path)

# 2. Gán các đường dẫn (Dùng hàm mới cho tất cả)
ffplay_exe = get_resource_path("ffplay.exe")
ffmpeg_path = get_resource_path("ffmpeg.exe")


ffplay_exe = get_resource_path("ffplay.exe")

test_url = "https://stream.zeno.fm/0r0xa792kwzuv"
# Kiểm tra thử xem có thấy không
if os.path.exists(ffmpeg_path):
    print(f"✅ Đã tìm thấy: {ffmpeg_path}")
else:
    print(f"❌ Vẫn không thấy file tại: {ffmpeg_path}")

def get_ffmpeg_path():
    if getattr(sys, 'frozen', False):
        # Nếu đang chạy file .exe sau khi đóng gói
        return os.path.join(sys._MEIPASS, "ffplay.exe")
    else:
        # Nếu đang chạy code .py bình thường
        return r"ffplay.exe"

def play_novec_radio(url):
    ffplay_bin = get_ffmpeg_path()
    # Chạy ffplay ẩn cửa sổ để trông như một phần mềm Radio xịn
    subprocess.Popen([ffplay_bin, "-nodisp", "-autoexit", url])    

def get_novec_greeting(current_user):
    # Lấy giờ từ hệ thống máy DELL của Việt
    hour = datetime.now().hour
    
    if 5 <= hour < 12:
        greeting = f"Good morning, {current_user.upper()}  Have a productive day ahead. ☀️"
    elif 12 <= hour < 18:
        greeting = f"Good afternoon, {current_user.upper()} NOVEC is always by your side. 🌤️"
    elif 18 <= hour < 22:
        greeting = f"Good evening, {current_user.upper()} Remember to take a break. 🌙"
    else:
        greeting = f"It's late, {current_user.upper()} Get some rest and stay healthy. 💤"
    
    return greeting

def run_internal_app(exe_name):
    try:
        # Tìm đường dẫn tuyệt đối của file exe nằm trong gói novec_os
        path = pkg_resources.resource_filename('novec_os', exe_name)
        
        if os.path.exists(path):
            subprocess.Popen([path], shell=True)
        else:
            print(f"Error[221]: {exe_name} not found at {path}")
    except Exception as e:
        print(f"Failed to launch {exe_name}: {e}")




def show_novec_logo_26_15():
    console = Console()
    
    # Định nghĩa danh sách 10 màu cho các khối vuông
    # Sử dụng tên màu chuẩn của Rich/CSS
    colors = [
        "red", "green", "blue", "yellow", "magenta", 
        "cyan", "orange1", "deep_pink1", "spring_green3", "purple", "dodger_blue1", "deep_sky_blue1"
    ]
    
    color_blocks_row = ""
    for col in colors:
        color_blocks_row += f"[{col}]████[/] "

    logo = """
                 ████████           ████                                        
               ████   ████         ████            ████        ███████████████   ███████████          
             ████     ████       ████   ██████████  ████       ████              ████
           ████       ████      ████   ███      ███  ████      ████              ████
         ████         ████     ████    ███      ███   ████     ████ ██████████   ████  
       ████           ████    ████     ███      ███    ████    ████              ████              ███ █  █
     ████             ████   ████      ███      ███     ████   ████              ████              █   █  █
   ████                █████████        ██████████        ████████  ██████████   ███████████       ███ ██ █
    """

    def in_logo_gradient():
    # 1. Tách logo thành danh sách các dòng (bỏ các dòng trống thừa ở đầu/cuối)
        lines = logo.strip('\n').split('\n')

        gradient_colors = [
            "cyan",             # Dòng 1: Xanh lơ sáng
            "turquoise2",       # Dòng 2: Xanh ngọc
            "sky_blue1",        # Dòng 3: Xanh da trời
            "deep_sky_blue1",   # Dòng 4: Xanh da trời đậm
            "dodger_blue1",     # Dòng 5: Xanh lam sáng
            "blue",             # Dòng 6: Xanh lam nguyên bản
            "royal_blue1",      # Dòng 7: Xanh hoàng gia
            "navy_blue"         # Dòng 8: Xanh đen (đáy)
        ]

        print("\n")
        for i, line in enumerate(lines):
           color_index = i if i < len(gradient_colors) else len(gradient_colors) - 1
           console.print(Text(line, style=f"bold {gradient_colors[color_index]}"))
           time.sleep(0.05)


    in_logo_gradient()
    a = f"""
    {color_blocks_row}
    {color_blocks_row}  [bold white](COLORS SUPPORTED BY RICH LIBRARY)[/]
    """
    console.print(a)

      

def setup_password():
    os.system('cls')
    print(f"{Fore.CYAN}=== NOVEC CLI SECURITY SETUP ===")
    pwd = input(f"{Fore.WHITE}Enter your new password (leave blank to disable): ")
    
    if pwd.strip() == "":
        if os.path.exists("system_config.txt"):
            os.remove("system_config.txt")
        print(f"{Fore.YELLOW}Password protection disabled.")
    else:
        with open("system_config.txt", "w", encoding="utf-8") as f:
            f.write(pwd)
        print(f"{Fore.GREEN}Password has been set successfully!")
    
    time.sleep(1.5)

def check_boot_password():
    if os.path.exists("system_config.txt"):
        with open("system_config.txt", "r", encoding="utf-8") as f:
            saved_pwd = f.read().strip()
        
        if saved_pwd: # If password exists
            wrong_count = 0
            while True:
                os.system('cls')
                print(f"{Fore.RED} [ SYSTEM LOCKED ]")
                user_pwd = input(f"{Fore.WHITE}Enter Access Password: ")
                
                if user_pwd == saved_pwd:
                    print(f"{Fore.GREEN}Authentication Successful!")
                    time.sleep(0.5)
                    break
                else:
                    wrong_count += 1
                    print(f"{Fore.RED}Access Denied! Attempt {wrong_count}")
                    
                    if wrong_count >= 5 and wrong_count < 10:
                        print(f"{Fore.YELLOW}HINT: Password has {len(saved_pwd)} characters. Starts with: '{saved_pwd[0]}...'")
                    
                    if wrong_count >= 10:  
                        print(f"{Fore.YELLOW}HINT: Your password is: '{saved_pwd}'")  
                    time.sleep(1.5)
def force_focus_and_f11():
    # Xóa màn hình cho sạch
    os.system('cls')
    # Chờ 0.5 giây để cửa sổ kịp hiện lên hoàn toàn
    time.sleep(0.5)
    # Nhấn F11
    pyautogui.press('f11')

force_focus_and_f11()

def loading_bar(filename="SYSTEM.SYS", size_mb=256, duration=1.5, bar_size=30): 
    # bar_size mặc định là 30, Việt có thể chỉnh lên 50 hoặc 10 tùy thích
    print(Fore.WHITE + f"Loading {filename}...")
    
    for i in range(101):
        progress = (i * bar_size) // 100
        bar = "█" * progress + "-" * (bar_size - progress)
        current_mb = (i * size_mb) // 100
        
        # In ra dòng trạng thái với độ dài bar_size đã chọn
        sys.stdout.write(f"\r{Fore.CYAN}[{bar}] {i}% | {current_mb}MB/{size_mb}MB \033[K")
        sys.stdout.flush()
        time.sleep(duration / 100)
    
    sys.stdout.write(f" {Fore.GREEN}[OK]\n")
    sys.stdout.flush()

def cyanboot_animation(text, delay=0.03, color=Fore.CYAN):
    for char in text:
        sys.stdout.write(color + Style.BRIGHT + char)
        sys.stdout.flush()
        time.sleep(delay)
    print()
def blueboot_animation(text, delay=0.03, color=Fore.BLUE):
    for char in text:
        sys.stdout.write(color + Style.BRIGHT + char)
        sys.stdout.flush()
        time.sleep(delay)
    print()
def rboot_animation(text, delay=0.03, color=Fore.RED):
    for char in text:
        sys.stdout.write(color + Style.BRIGHT + char)
        sys.stdout.flush()
        time.sleep(delay)
    print()    
def yellowboot_animation(text, delay=0.03, color=Fore.YELLOW):
    for char in text:
        sys.stdout.write(color + Style.BRIGHT + char)
        sys.stdout.flush()
        time.sleep(delay)
    print()
def lblueboot_animation(text, delay=0.03, color=Fore.LIGHTBLUE_EX):
    for char in text:
        sys.stdout.write(color + Style.BRIGHT + char)
        sys.stdout.flush()
        time.sleep(delay)
    print() 
def whiteboot_animation(text, delay=0.03, color=Fore.LIGHTWHITE_EX):
    for char in text:
        sys.stdout.write(color + Style.BRIGHT + char)
        sys.stdout.flush()
        time.sleep(delay)
    print()     
def cyber_defense_service():
    """Luồng này chạy vĩnh cửu để canh gác hệ thống NOVEC"""
    global system_status
    while True:
        # Giả lập quét virus mỗi 30 giây
        system_status["is_scanning"] = True
        time.sleep(5) # Quét trong 5 giây
        
        # Ngẫu nhiên phát hiện 'mối đe dọa'
        if random.random() < 0.2: # 20% khả năng có mã độc
            system_status["threats_found"] += 1
            system_status["security_level"] = "Warning"
        
        system_status["is_scanning"] = False
        system_status["last_scan"] = datetime.now().strftime("%H:%M:%S")
        
        # Nghỉ 30 giây trước lần quét tiếp theo
        time.sleep(30)

# Kích hoạt dịch vụ bảo vệ ngay khi mở NOVEC


def play_startup_sound(file_name):
    # Lấy đường dẫn thư mục đang chạy file EXE
    if getattr(sys, 'frozen', False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    
    file_path = os.path.join(base_path, file_name)
    ffplay_path = os.path.join(base_path, "ffplay.exe")

    if os.path.exists(file_path) and os.path.exists(ffplay_path):
        # Chạy ẩn, tự đóng khi xong, không hiện cửa sổ
        subprocess.Popen([ffplay_path, "-nodisp", "-autoexit", "-loglevel", "quiet", file_path])
    else:
        print(f" Không tìm thấy file: {file_name} hoặc ffplay.exe")

def image_to_ascii(image_path, new_width=100):
    try:
        img = Image.open(image_path)
        
        # Tính toán tỷ lệ để ảnh không bị méo
        width, height = img.size
        aspect_ratio = height / width
        # Ký tự ASCII thường cao gấp đôi chiều rộng, nên ta nhân 0.5 để cân bằng
        new_height = int(aspect_ratio * new_width * 0.5)
        
        img = img.resize((new_width, new_height))
        img = img.convert("L") # Chuyển sang đen trắng
        
        chars = ["@", "#", "S", "%", "?", "*", "^", ".", ":", ",", "_"]
        pixels = img.getdata()
        
        ascii_str = ""
        for pixel in pixels:
            ascii_str += chars[pixel // 25]
            
        ascii_img = ""
        for i in range(0, len(ascii_str), new_width):
            ascii_img += ascii_str[i : i + new_width] + "\n"
            
        return ascii_img
    except Exception as e:
        return f"Error: {e}"



def novec_line():
    columns, _ = shutil.get_terminal_size()
    
    # Tạo đường kẻ bằng ký tự "=" với độ dài bằng đúng chiều rộng cửa sổ
    line = "=" * columns
    
    # In ra với màu Cyan cho giống ảnh của Việt
    print(Fore.CYAN + line)
def chart():
    # 1. Lấy dữ liệu ổ cứng
    total, used, free = shutil.disk_usage("C:")
    used_gb = used // (2**30)
    free_gb = free // (2**30)
    
    # 2. Cấu hình biểu đồ Plotext
    plt.clf()
    plt.plotsize(35, 12)
    plt.bar(["Used", "Free"], [used_gb, free_gb], color="cyan")
    
    plt.canvas_color("black")
    plt.axes_color("black")
    plt.ticks_color("white")
    plt.title("STORAGE (GB)")
    
    # 3. Xuất biểu đồ ra dạng ANSI để Rich có thể đọc được
    plt.build()
    return Text.from_ansi(plt.build())
def menu():
    # Xóa màn hình cho sạch trước khi in Menu
    console.clear()

    # --- NỘI DUNG (Việt có thể thay đổi văn bản tùy ý) ---
    system_info_content = """
[bold cyan]⌨️TYPE M.number [/bold cyan]
[cyan]----------------------------------------------------[/cyan]
[bold cyan][1]: CLI Weather app          [15]: MEMORY GAME[/bold cyan]
[bold cyan][2]: Novec CLI CS             [17]: NEWS[/bold cyan]
[bold cyan][3]: The Glitch in 2200       [18]: WEATHER[/bold cyan]
[bold cyan][4]: currency conversion      [19]: CLI TEXT EDITOR[/bold cyan]
[bold cyan][5]: Novec TEXT               [20]: NOVEC CALENDAR[/bold cyan]
[bold cyan][6]: NOVEC HEALTH             [21]: FLIPMASTER GAME[/bold cyan]
[bold cyan][7]: SYSTEM(test)             [22/setting]: SETTING[/bold cyan]
[bold cyan][8/help]: HELP                [23]: NOVEC READFILE[/bold cyan]
[bold cyan][9]: Novec TEXT               [24]: GEMINI-CLI[/bold cyan]
[bold cyan][13]: Novec nvec conv         [25]: GOOGLE-CLI[/bold cyan]
[bold cyan][26]: N.RADIO                 [27]: EXCEL-CLI[/bold cyan]
[bold cyan][28]: N.Racer                 [29]: Horse racing[/bold cyan]
    """


    # --- TẠO CÁC PANEL ---
    left_panel = Panel(
        system_info_content.strip(), 
        title="[bold white]System Info[/bold white]", 
        border_style="bright_blue",
        expand=False
    )

    scan_status = "[bold green]IDLE[/bold green]" if not system_status["is_scanning"] else "[blink bold yellow]SCANNING...[/blink bold yellow]"
    defense_content = f"""
[bold cyan]SECURITY :[/bold cyan] {system_status['security_level']}
[bold cyan]PROCESS  :[/bold cyan] {scan_status}
[bold red]THREATS  :[/bold red] [bold red]{system_status['threats_found']}[/bold red] Malware
[bold white]LAST SCAN:[/bold white] {system_status['last_scan']}
    """

    # --- 2. TẠO PANEL MỚI ---
    defense_panel = Panel(
        defense_content.strip(), 
        title="[bold red]Cyber-Defense[/bold red]", 
        border_style="red",
        expand=False
    )

    # --- SẮP XẾP HÀNG NGANG BẰNG TABLE GRID ---
    table = Table.grid(padding=(0, 2)) 
    table.add_column() # Cột cho System Info
    table.add_column() # Cột cho 5 Điều Bác Hồ
    table.add_column() # Cột cho Biểu đồ

    # Thêm 3 phần vào một dòng duy nhất
    # Dùng "\n" để căn chỉnh biểu đồ xuống cho đều với các Panel
    show_novec_logo_26_15()
    table.add_row(left_panel, Text.assemble("\n", chart()))

    console.print(table)
    
def temple_intro():
    w = Fore.WHITE + Style.BRIGHT
    g = Fore.GREEN
    r = Fore.RED
    y = Fore.YELLOW
    b = Fore.BLUE
    gray = Fore.LIGHTBLACK_EX
    res = Style.RESET_ALL
    # Logo ASCII khổ lớn phong cách TempleOS
    logo = [
                r"""




    nnnnnnnn        nnnnn                            oooooooooooo     
    nnnnnnnnn       nnnnn                          oooooooooooooooo   
    nnnnnnnnnn      nnnnn                         oooo          oooo                     
    nnnnn nnnnn     nnnnn                         ooo            ooo                    
    nnnnn  nnnnn    nnnnn                         ooo            ooo         
    nnnnn   nnnnn   nnnnn                         ooo            ooo    
    nnnnn    nnnnn  nnnnn                         ooo            ooo                           
    nnnnn     nnnnn nnnnn                         ooo            ooo                  
    nnnnn      nnnnnnnnnn                          oooooooooooooooo       
    nnnnn       nnnnnnnnn                           oooooooooooooo         
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn                 oooooooooooo     
    nnnnnnnnn       nnnnn               oooooooooooooooo   
    nnnnnnnnnn      nnnnn              oooo          oooo                     
    nnnnn nnnnn     nnnnn              ooo            ooo                    
    nnnnn  nnnnn    nnnnn              ooo            ooo         
    nnnnn   nnnnn   nnnnn              ooo            ooo    
    nnnnn    nnnnn  nnnnn              ooo            ooo                           
    nnnnn     nnnnn nnnnn              ooo            ooo                  
    nnnnn      nnnnnnnnnn               oooooooooooooooo       
    nnnnn       nnnnnnnnn                oooooooooooooo         

     
        """,
        r"""




    nnnnnnnn        nnnnn          oooooooooooo     
    nnnnnnnnn       nnnnn        oooooooooooooooo   
    nnnnnnnnnn      nnnnn       oooo          oooo                     
    nnnnn nnnnn     nnnnn       ooo            ooo                    
    nnnnn  nnnnn    nnnnn       ooo            ooo         
    nnnnn   nnnnn   nnnnn       ooo            ooo    
    nnnnn    nnnnn  nnnnn       ooo            ooo                           
    nnnnn     nnnnn nnnnn       ooo            ooo                  
    nnnnn      nnnnnnnnnn        oooooooooooooooo       
    nnnnn       nnnnnnnnn         oooooooooooooo         
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv        
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv         
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv                            
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv                        
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv        
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv   
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv                          
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv                      
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvve
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvv
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv        
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv       
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv                             
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv                        
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv         
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv                        
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                     
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvve
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvv
                                                                                                                                                    
     
        """,
        
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv           
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv         
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv                           
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv                          
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv        
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                       
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                     
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvve
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvv
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv           
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv         
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv                            
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv                          
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv         
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvv
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                       
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                     
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvve
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvv
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv           
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv       
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv                              
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv                        
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvv     
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvv
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                       
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                     
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvve
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvv
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv            
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv                              
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                    
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvv     
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvv
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                       
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                     
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvve
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvv
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv            
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv         
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                       
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                    
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvv     
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvv
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                       
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                     
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvve
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvv
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvv   
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvv 
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                       
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                    
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvv     
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvv
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                       
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                     
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvve
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvv
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee  
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                       
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                    
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee     
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee 
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                       
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                     
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee 
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee  
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                       cccccc
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                      ccc   ccc
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee     ccc
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee     ccc   ccc
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                       cccccc
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                     
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee 
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee      cccccccccccc
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                      cccc       cccc
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                      cccc
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee     cccc
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee     cccc
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                      cccc
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                      cccc       cccc
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee      cccccccccccc
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee 
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    ccccccccccccc          
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee   ccccccccccccccc    ██████████       ████████
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                   ccccc        ccc            ████   ███      ███
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                   cccc                        ████   ███      ███
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee  cccc                ██████████     ███      ███
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee  cccc                ████           ███      ███
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                   cccc                ████           ███      ███
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                   ccccc        ccc    ████████████     ████████  
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee   ccccccccccccccc    
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee    cccccccccccc    
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    ccccccccccccc          
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee   ccccccccccccccc    ██████████            ████  
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                   ccccc        ccc            ████          ████
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                   cccc                        ████          ████
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee  cccc                ██████████            ████
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee  cccc                ████                  ████
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                   cccc                ████                  ████
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                   ccccc        ccc    ████████████          ████
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee   ccccccccccccccc    
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee    cccccccccccc    
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    ccccccccccccc          
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee   ccccccccccccccc    ██████████      ██████████
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                   ccccc        ccc            ████            ████
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                   cccc                        ████            ████
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee  cccc                ██████████      ██████████
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee  cccc                ████            ████
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                   cccc                ████            ████
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                   ccccc        ccc    ████████████    ██████████ 
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee   ccccccccccccccc    
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee    cccccccccccc    
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    ccccccccccccc          
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee   ccccccccccccccc    ██████████      █████████
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                   ccccc        ccc            ████          ████
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                   cccc                        ████          ████
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee  cccc                ██████████      ████████
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee  cccc                ████                  ████
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                   cccc                ████                  ████
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                   ccccc        ccc    ████████████    █████████  
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee   ccccccccccccccc    
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee    cccccccccccc    
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    ccccccccccccc          
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee   ccccccccccccccc    ██████████      ████    ████
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                   ccccc        ccc            ████    ████    ████  
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                   cccc                        ████    ████    ████
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee  cccc                ██████████      ████████████
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee  cccc                ████                    ████
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                   cccc                ████                    ████
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                   ccccc        ccc    ████████████            ████
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee   ccccccccccccccc    
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee    cccccccccccc    
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    ccccccccccccc          
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee   ccccccccccccccc    ██████████      ██████████    
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                   ccccc        ccc            ████    ████      
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                   cccc                        ████    ████    
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee  cccc                ██████████      █████████
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee  cccc                ████                    ███
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                   cccc                ████                    ███
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                   ccccc        ccc    ████████████    ██████████
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee   ccccccccccccccc    
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee    cccccccccccc    
                                                                                                                                                    
     
        """,
        r"""




    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    ccccccccccccc          
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee   ccccccccccccccc    ██████████      ██████████    
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                   ccccc        ccc            ████    ███      
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                   cccc                        ████    ███    
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee  cccc                ██████████      █████████
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee  cccc                ████            ███     ███
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                   cccc                ████            ███     ███
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                   ccccc        ccc    ████████████    ██████████
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee   ccccccccccccccc    
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee    cccccccccccc    
                                                                                                                                                    
     
        """,
        f"""




    
    nnnnnnnn        nnnnn     oooooooooooo   vvvvv         vvvvveeeeeeeeeeeeeeeee    ccccccccccccc          
    nnnnnnnnn       nnnnn   oooooooooooooooo  vvvvv        vvvvveeeeeeeeeeeeeeeee   ccccccccccccccc    ██████████      ██████████    
    nnnnnnnnnn      nnnnn  oooo          oooo  vvvvv       vvvvv                   ccccc        ccc            ████    ███      
    nnnnn nnnnn     nnnnn  ooo            ooo   vvvvv      vvvvv                   cccc                        ████    ███    
    nnnnn  nnnnn    nnnnn  ooo            ooo    vvvvv     vvvvveeeeeeeeeeeeeeeee  cccc                ██████████      █████████
    nnnnn   nnnnn   nnnnn  ooo            ooo     vvvvv    vvvvveeeeeeeeeeeeeeeee  cccc                ████            ███     ███
    nnnnn    nnnnn  nnnnn  ooo            ooo      vvvvv   vvvvv                   cccc                ████            ███     ███
    nnnnn     nnnnn nnnnn  ooo            ooo       vvvvv  vvvvv                   ccccc        ccc    ████████████    ██████████
    nnnnn      nnnnnnnnnn   oooooooooooooooo         vvvvvvvvvveeeeeeeeeeeeeeeeee   ccccccccccccccc    
    nnnnn       nnnnnnnnn    oooooooooooooo           vvvvvvvvvveeeeeeeeeeeeeeeee    cccccccccccc     
          
                                                                                                                                                    


        {w}STARTUP SOUND BY MICROSOFT WINDOWS 2000 ______ © Microsoft Corporation. All rights reserved.
        {w}GEMINI-CLI 3.1 BY GOOGLE
        {w}copyright © 2026 Nguyễn Lý Nam Việt. All rights reserved
        {w}in cooperation with PTK Group(Phung Tuan Kiet)                                                                                                                                          
     
        """
        
    ]
    
    try:
        # Chạy qua từng khung hình đúng 1 lần
        for frame in logo:
            os.system('cls' if os.name == 'nt' else 'clear')
            print(Fore.BLUE + Style.BRIGHT + frame)
            # Tốc độ chuyển cảnh (0.3 giây mỗi bước để người dùng kịp nhìn chữ hiện ra)
            time.sleep(0.2) 
            
        # Sau khi hiện khung hình cuối cùng, dừng lại 1 giây để người dùng đọc
        time.sleep(1)

    except KeyboardInterrupt:
        # Nhấn Ctrl+C để bỏ qua Intro nếu lỡ tay chạy lại
        pass 

    os.system('cls')

def play_novec_theme():
    # Cấu trúc: (Tên nốt, Độ dài tính bằng miligiây)
    melody = [
        ('E5', 150), ('G5', 150), ('A5', 300), 
        ('E5', 150), ('G5', 150), ('B5', 150), ('A5', 300),
        ('Rest', 200),
        ('E5', 150), ('D5', 150), ('C5', 300)
    ]
    
    while True: # Vòng lặp để nhạc phát liên tục hoặc bỏ while nếu chỉ muốn phát 1 lần
        for note, duration in melody:
            if note == 'Rest':
                time.sleep(duration / 1000)
            else:
                winsound.Beep(notes[note], duration)
            time.sleep(0.05) # Khoảng nghỉ nhỏ giữa các nốt cho đỡ chói tai
        time.sleep(5)
def novec_horse_racing():
    # --- INITIAL SETUP ---
    init(autoreset=True)
    # Fix 'GRAY' Error[229] by using LIGHTBLACK_EX
    gray = Fore.LIGHTBLACK_EX
    cyan = Fore.CYAN + Style.BRIGHT
    green = Fore.GREEN + Style.BRIGHT
    red = Fore.RED + Style.BRIGHT
    yellow = Fore.YELLOW + Style.BRIGHT
    white = Fore.WHITE + Style.BRIGHT
    res = Style.RESET_ALL

    balance = 20  # Starting Money
    bet_cost = 5
    win_reward = 10 # Total profit if win
    
    # --- SUB-FUNCTION: LOGO ---
    def show_header():
        os.system('cls')
        print(green + "   /  /  /  /  /  /  /  /  /  /  /  /  /  /  /  /  /")
        print(white + "             NOVEC HORSE RACING v1.8")
        print(green + "   /  /  /  /  /  /  /  /  /  /  /  /  /  /  /  /  /")
        print(f"\n{yellow}  CURRENT BALANCE: ${balance} {white}| {cyan}BET: ${bet_cost} per race")
        print(white + "  " + "─" * 50)

    # --- MAIN GAME LOOP ---
    while balance >= bet_cost:
        show_header()
    
        # 1. Horse Selection
        horses = ["KIET", "GIA HUY", "MINH HUY", "THANH TAI", "KIM NGAN"]
        print(f"{white}  SELECT YOUR CHAMPION (1-5):")
        for i, h in enumerate(horses):
            print(f"  {cyan}[{i+1}]{white} {h}")
        print(f"  {gray}(Type 'exit' to quit)")

        choice = input(f"\n{yellow}  Your Choice: {white}").strip().lower()
        
        if choice == 'exit':
            break
        
        if not choice.isdigit() or not (1 <= int(choice) <= 5):
            print(f"{red}  [!] Invalid selection! Please pick 1 to 5.")
            time.sleep(1)
            continue

        chosen_index = int(choice) - 1
        balance -= bet_cost # Deduct money
        
        # 2. Start Animation
        os.system('cls')
        print(f"\n{cyan}  SYSTEM: Initializing Racing Engine...")
        time.sleep(0.7)
        print(f"{cyan}  SYSTEM: Powered by Google Search Data... OK!")
        time.sleep(0.5)

        # 3. Race Execution
        track_len = 35
        positions = [0, 0, 0, 0, 0]
        winner = -1
        
        while winner == -1:
            os.system('cls')
            print(f"{white}   === RACING IN PROGRESS (NOVEC CLI) ===\n")
            
            for i in range(5):
                # Random movement logic
                positions[i] += random.randint(0, 3)
                
                # Draw Track
                lane = ["-"] * track_len
                pos = min(positions[i], track_len - 1)
                lane[pos] = green + "♞" + white if i == chosen_index else white + "♘"
                
                track_ui = "".join(lane)
                color_lane = cyan if i == chosen_index else gray
                print(f"  {color_lane}{horses[i]:<10} |{track_ui}| FINISH")
                
                if positions[i] >= track_len - 1:
                    winner = i
            
            time.sleep(0.1)

        # 4. Result Processing
        os.system('cls')
        print(f"\n{yellow}   === RACE FINISHED! ===\n")
        print(f"  WINNER: {yellow}{horses[winner]}!")
        show_novec_logo_26_15()
        menu()
        if winner == chosen_index:
            # Win logic: Get back $5 bet + $10 reward = $15
            balance += (bet_cost + win_reward)
            print(f"  {green}RESULT: YOU WON! +${win_reward}")
        else:
            # Lose logic: Already deducted $5, no more money added
            print(f"  {red}RESULT: YOU LOST! -${bet_cost}")

        print(f"\n{white}  NEW BALANCE: {yellow}${balance}")
        print(f"{gray}  Press any key for next race...")
        msvcrt.getch()

    # --- GAME OVER ---
    os.system('cls')
    print(red + """
     ██████   █████  ███    ███ ███████        ██████  ██    ██ ███████ ██████ 
    ██       ██   ██ ████  ████ ██            ██    ██ ██    ██ ██      ██   ██
    ██   ███ ███████ ██ ████ ██ █████         ██    ██ ██    ██ █████   ██████ 
    ██    ██ ██   ██ ██  ██  ██ ██            ██    ██  ██  ██  ██      ██   ██
    ██████   ██   ██ ██      ██ ███████        ██████    ████   ███████ ██   ██
    """)
    print(f"{yellow}  FINAL BALANCE: ${balance}")
    print(f"{white}  Returning to NOVEC CMD... See you later, Nam Viet!")
    time.sleep(2)
    show_novec_logo_26_15()
    menu()








def bren():
    folder_path = input(Fore.WHITE + " > Enter folder path: ").strip()
    if not os.path.isdir(folder_path):
        print(Fore.RED + " [!] Error: Folder not found!")
        return
    new_name = input(Fore.WHITE + " > Enter new common name: ").strip()
    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    
    if not files:
        print(Fore.YELLOW + " [!] No files found in this folder.")
        return

    print(Fore.CYAN + f" [*] Found {len(files)} files. Starting to rename...")
    count = 0
    for filename in files:
        count += 1
        # Lấy đuôi file (ví dụ: .jpg, .png)
        file_ext = os.path.splitext(filename)[1]
        
        # Tạo tên mới theo định dạng: Ten_Moi_1.jpg
        new_filename = f"{new_name}_{count}{file_ext}"
        
        # Đường dẫn cũ và mới
        old_file = os.path.join(folder_path, filename)
        new_file = os.path.join(folder_path, new_filename)
        
        try:
            os.rename(old_file, new_file)
            print(Fore.GREEN + f" [✔] {filename}  --->  {new_filename}")
        except Exception as e:
            print(Fore.RED + f" [✘] Error renaming {filename}: {e}")

    print("-" * 40)
    print(Fore.WHITE + f"[✔] Successfully renamed {count} files!")
    input(Fore.WHITE + "\nPress Enter to return to NOVEC-CLI...")


def start_novec_maze():
    # --- CONFIGURATION (Size of Maze) ---
    width = 50  # Needs to be an odd number
    height = 21 # Needs to be an odd number
    player_hp = 100
    os.system('cls')
    
    # fixGRAY Error[229] by using LIGHTBLACK_EX
    gray = Fore.LIGHTBLACK_EX
    cyan = Fore.CYAN + Style.BRIGHT
    green = Fore.GREEN
    red = Fore.RED + Style.BRIGHT
    white = Fore.WHITE + Style.BRIGHT
    res = Style.RESET_ALL

    # Define ASCII characters for maze elements
    # Using Unicode symbols for classic look
    wall = green + "▓" + res  # Walls are green blocks
    path = " "                # Empty path
    player = white + "웃" + res # Player icon (Nam Việt)
    exit_door = red + "✮" + res # Exit sign (Red star)

    print(cyan + "INITIALIZING GOOGLE MAZE ENGINE... OK!")
    time.sleep(1)
    
    # 1. MAZE GENERATION (Randomized Prim's Algorithm - Simple version)
    # Start with a grid of walls
    maze = [[wall for _ in range(width)] for _ in range(height)]
    
    # Helper for checking boundaries
    def is_valid(x, y):
        return 0 <= x < width and 0 <= y < height

    # Function to create path
    def generate_maze(x, y):
        maze[y][x] = path
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)] # S, E, N, W
        random.shuffle(dirs)
        for dx, dy in dirs:
            nx, ny = x + dx*2, y + dy*2 # Check cell 2 spaces away
            if is_valid(nx, ny) and maze[ny][nx] == wall:
                # Turn wall into path between cells
                maze[y + dy][x + dx] = path
                generate_maze(nx, ny) # Recursion

    # Generate starting from middle of top edge
    generate_maze(width // 2, 0)
    
    # Open start and end points
    maze[0][width // 2] = path # Entrance
    px, py = width // 2, 0      # Initial Player Pos

    # Add EXIT door near bottom edge randomly
    ex = random.randint(1, width - 2)
    maze[height - 1][ex] = exit_door
    
    def draw_maze():
        os.system('cls')
        print(white + "╔" + "═" * width + "╗")
        print(Fore.YELLOW + f"  NOVEC ESCAPE | Nam Viet's OS | HP: {player_hp}")
        print(white + "╚" + "═" * width + "╝\n")
        
        # Draw grid
        for y in range(height):
            line = ""
            for x in range(width):
                if x == px and y == py:
                    line += player
                else:
                    line += maze[y][x]
            print(line)
        
        print("\n" + gray + " Controls: [W] Up | [A] Left | [S] Down | [D] Right  (Ctrl+C to Quit)" + res)

    # --- MAIN GAME LOOP ---
    draw_maze()
    game_won = False

    try:
        while player_hp > 0:
            # Check if victory
            if maze[py][px] == exit_door:
                game_won = True
                break

            # Check instant keypress
            if msvcrt.kbhit():
                key = msvcrt.getch().lower()
                dx, dy = 0, 0
                if key == b'w': dy = -1
                elif key == b'a': dx = -1
                elif key == b's': dy = 1
                elif key == b'd': dx = 1

                # Check boundary & wall collision
                nx, ny = px + dx, py + dy
                if is_valid(nx, ny):
                    if maze[ny][nx] == wall:
                        player_hp -= 1 # Lose 1 HP if hitting wall
                    else:
                        # Update player position
                        px, py = nx, ny
                
                # Slogan simulation during game
                slogans = [
                    "Microsoft Legacy: numbers tell a story, solve yours!",
                    "NOVEC SPREADSHEET: Empowering Nam Viet's data.",
                    "Excel is the Pioneer: We create.",
                ]
                print(f"{gray}\n[SYSTEM TIP] {random.choice(slogans)}{res}", end='')
                
                draw_maze() # Re-draw screen

            time.sleep(0.01)

    except KeyboardInterrupt:
        pass # Ctrl+C exits

    # --- RESULTS ---
    os.system('cls')
    if game_won:
        y = Fore.YELLOW + Style.BRIGHT
        res = Style.RESET_ALL
        print(f"\n{green}██  ██  ██  ██  ██    ██")
        print(f"{green}██  ██  ██  ██  ████  ██")
        print(f"{green}██  ██  ██  ██  ██  ████")
        print(f"{green} ████████   ██  ██    ██")
        print(f"\n{y} Nam Viet, numbers tell a story of Escape! You Won! {res}")
        print(Fore.CYAN + " CREDITS: special thanks to microsoft for the inspiration of excel." + res)
    else:
        print(red + """
     ██████   █████  ███    ███ ███████        ██████  ██    ██ ███████ ██████ 
    ██       ██   ██ ████  ████ ██            ██    ██ ██    ██ ██      ██   ██
    ██   ███ ███████ ██ ████ ██ █████         ██    ██ ██    ██ █████   ██████ 
    ██    ██ ██   ██ ██  ██  ██ ██            ██    ██  ██  ██  ██      ██   ██
    ██████   ██   ██ ██      ██ ███████        ██████    ████   ███████ ██   ██
    """)
    time.sleep(2)
    os.system('cls')
    show_novec_logo_26_15()
    menu()       
def start_novec_maze():
    # --- CONFIGURATION (Size of Maze) ---
    width = 50  # Needs to be an odd number
    height = 21 # Needs to be an odd number
    player_hp = 100
    os.system('cls')
    
    # fixGRAY Error[229] by using LIGHTBLACK_EX
    gray = Fore.LIGHTBLACK_EX
    cyan = Fore.CYAN + Style.BRIGHT
    green = Fore.GREEN
    red = Fore.RED + Style.BRIGHT
    white = Fore.WHITE + Style.BRIGHT
    res = Style.RESET_ALL

    # Define ASCII characters for maze elements
    # Using Unicode symbols for classic look
    wall = green + "▓" + res  # Walls are green blocks
    path = " "                # Empty path
    player = white + "웃" + res # Player icon (Nam Việt)
    exit_door = red + "✮" + res # Exit sign (Red star)

    print(cyan + "INITIALIZING GOOGLE MAZE ENGINE... OK!")
    time.sleep(1)
    
    # 1. MAZE GENERATION (Randomized Prim's Algorithm - Simple version)
    # Start with a grid of walls
    maze = [[wall for _ in range(width)] for _ in range(height)]
    
    # Helper for checking boundaries
    def is_valid(x, y):
        return 0 <= x < width and 0 <= y < height

    # Function to create path
    def generate_maze(x, y):
        maze[y][x] = path
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)] # S, E, N, W
        random.shuffle(dirs)
        for dx, dy in dirs:
            nx, ny = x + dx*2, y + dy*2 # Check cell 2 spaces away
            if is_valid(nx, ny) and maze[ny][nx] == wall:
                # Turn wall into path between cells
                maze[y + dy][x + dx] = path
                generate_maze(nx, ny) # Recursion

    # Generate starting from middle of top edge
    generate_maze(width // 2, 0)
    
    # Open start and end points
    maze[0][width // 2] = path # Entrance
    px, py = width // 2, 0      # Initial Player Pos

    # Add EXIT door near bottom edge randomly
    ex = random.randint(1, width - 2)
    maze[height - 1][ex] = exit_door
    
    def draw_maze():
        os.system('cls')
        print(white + "╔" + "═" * width + "╗")
        print(Fore.YELLOW + f"  NOVEC ESCAPE | Nam Viet's OS | HP: {player_hp}")
        print(white + "╚" + "═" * width + "╝\n")
        
        # Draw grid
        for y in range(height):
            line = ""
            for x in range(width):
                if x == px and y == py:
                    line += player
                else:
                    line += maze[y][x]
            print(line)
        
        print("\n" + gray + " Controls: [W] Up | [A] Left | [S] Down | [D] Right  (Ctrl+C to Quit)" + res)

    # --- MAIN GAME LOOP ---
    draw_maze()
    game_won = False

    try:
        while player_hp > 0:
            # Check if victory
            if maze[py][px] == exit_door:
                game_won = True
                break

            # Check instant keypress
            if msvcrt.kbhit():
                key = msvcrt.getch().lower()
                dx, dy = 0, 0
                if key == b'w': dy = -1
                elif key == b'a': dx = -1
                elif key == b's': dy = 1
                elif key == b'd': dx = 1

                # Check boundary & wall collision
                nx, ny = px + dx, py + dy
                if is_valid(nx, ny):
                    if maze[ny][nx] == wall:
                        player_hp -= 1 # Lose 1 HP if hitting wall
                    else:
                        # Update player position
                        px, py = nx, ny
                
                # Slogan simulation during game
                slogans = [
                    "Microsoft Legacy: numbers tell a story, solve yours!",
                    "NOVEC SPREADSHEET: Empowering Nam Viet's data.",
                    "Excel is the Pioneer: We create.",
                ]
                print(f"{gray}\n[SYSTEM TIP] {random.choice(slogans)}{res}", end='')
                
                draw_maze() # Re-draw screen

            time.sleep(0.01)

    except KeyboardInterrupt:
        pass # Ctrl+C exits

    # --- RESULTS ---
    os.system('cls')
    if game_won:
        y = Fore.YELLOW + Style.BRIGHT
        res = Style.RESET_ALL
        print(f"\n{green}██  ██  ██  ██  ██    ██")
        print(f"{green}██  ██  ██  ██  ████  ██")
        print(f"{green}██  ██  ██  ██  ██  ████")
        print(f"{green} ████████   ██  ██    ██")
        print(f"\n{y} Nam Viet, numbers tell a story of Escape! You Won! {res}")
        print(Fore.CYAN + " CREDITS: special thanks to microsoft for the inspiration of excel." + res)
    else:
        print(red + """
     ██████   █████  ███    ███ ███████        ██████  ██    ██ ███████ ██████ 
    ██       ██   ██ ████  ████ ██            ██    ██ ██    ██ ██      ██   ██
    ██   ███ ███████ ██ ████ ██ █████         ██    ██ ██    ██ █████   ██████ 
    ██    ██ ██   ██ ██  ██  ██ ██            ██    ██  ██  ██  ██      ██   ██
    ██████   ██   ██ ██      ██ ███████        ██████    ████   ███████ ██   ██
    """)
    time.sleep(2)
    os.system('cls')
    show_novec_logo_26_15
    menu()




def novec_status_bar():
    while True:
        # Lấy thời gian và ngày hiện tại
        t = time.strftime("%H:%M:%S")
        d = time.strftime("%d/%m/%Y")
        # Thay đổi tiêu đề của cửa sổ Terminal
        # Cú pháp: title [Nội dung]
        os.system(f"title NOVEC CLI v{ver} -- [ USER: {current_user.upper()} ] -- [ TIME: {t} | {d} ]")
        time.sleep(1) 
        # Cập nhật mỗi giây # Cập nhật mỗi giây
# --- QUY TRÌNH ĐĂNG NHẬP ---



system_status = {
    "is_scanning": False,
    "threats_found": 0,
    "last_scan": "N/A",
    "security_level": "Safe"
}

def startup_sequence(current_user):
    # 1. Loading Spinner Effect (English Version)
    with console.status("[bold cyan]Initializing NOVEC OS Modules...", spinner="dots"):
        time.sleep(2) # Simulating data loading
        
    with console.status("[bold cyan]Scanning System Security...", spinner="dots"):
        time.sleep(1.5)
        # Random threat detection for startup
        has_threats = random.choice([True, False])
    
    
    console.print(f"[bold green]✔ System Secure. Welcome back, {current_user.upper()}![/bold green]")
    time.sleep(1)
def get_status_bar():
    """Chỉ hiển thị RAM và CPU hiện tại (Không chạy thời gian thực)"""
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    
    # Màu sắc cảnh báo thông minh
    cpu_color = "green" if cpu < 50 else "yellow" if cpu < 80 else "red"
    ram_color = "green" if ram < 50 else "yellow" if ram < 80 else "red"
    
    status_content = Text.assemble(
        (f" 💻 SYSTEM LOAD: ", "bold black"),
        (f" CPU {cpu}% ", f"bold {cpu_color}"),
        (" | ", "black"),
        (f" RAM {ram}% ", f"bold {ram_color}"),
        (" | ", "black"),
        (f" 🛡️ SHIELD: ", "bold black"), ("ACTIVE ", "bold cyan")
    )
    
    return Panel(status_content, style="on white", expand=True, border_style="black", padding=0)


current_radio = None 
ffplay_path = os.path.join(os.getcwd(), "ffplay.exe")

user_name = "Guest"
user_school = "N/A"
user_age = "N/A"
user_location = "N/A"
user_email = "N/A"

def show_manual():
    
    mct = f"""
    - version{ver}
{intro_en1}
[ 💻 Installation instructions for Windows operating system ]

- HOW TO INSTALL TELNET
[1] LOCATE: Find 'Telnet Client' in the list.
[2] ENABLE: Check the box and click 'OK'.
[3] DEPLOY: Wait 30s, then type 'map' to start.


[ 💻 SYSTEM & MATH ]

 • Variables   : x = 5 (Assign value to x)
 • Math Ops    : + - * / % ** (Basic & Power)
 • Functions   : sqrt, sin, cos, tan (Math library)
 • Morse Code  : print[morse("---..")]
 • realtime    : flthe time in pixel art.
 • systeminfo  : show system info.
 • count]>[list] / count]<[list]  : Count and sort the elements in a list.
 • nvec.e:      : Encode UTF-8 to nvec-2
 • set          : Move a variable into the variable environment.
 • count]: 10sec/min/hour... : Countdown timer.
 • conv.ascii a.() 20/... :  convert image to ascii art
 • do.cmd]     : execute command in MS CMD
 • py print("")     : execute basic python command 
 • restart     : Restart the Novec-CLI system 


[ 📂 FILE SYSTEM ]
 • pwd         : flcurrent directory path
 • ls / fl     : List files and folders
 • mkdir [name] : Create a new directory
 • rm [name]   : Delete file/folder (y/n confirm)
 • run [file]  : Execute .exe or .py file
 • Search 'Keyword' filename    : Close a .exe frozen application.
 • rename [old]: Rename file/folder (Include extension)
 • kill a.exe  : Close a .exe frozen application.
 • excel a.xlsx  : Open excel file
 • run.python file path  : Run python program
 • read t.txt  : Display file contents 
 • info t.txt  : Display file information
 • tree path   : List the files and folders in a directory in a tree structure.
 • conv.nvec a.txt : Convert the .txt file into nvec-1 encoding.
 • unconv.nvec a.txt.nvec : Convert the .nvec file, which is encoded in nvec-1, into a .txt file.
 • nvec.zip folder : Zip a folder.
 • play: filepath : Run a .wav file in Novec
 • conv.hex       : Convert text to hex
 • conv.text      : Convert hex to text
 • text.count     : Count words in a text
 • clean file path : Clean up and organize files in the folder.
 • cp-exe: file path  :Compress into a single executable file.
 • bren file path : Rename multiple files in a folder.
 • cltemp         : Clean up the temp folder.
 
 ==> Note: The file path must not contain quotation marks (" or ')



[ 🛠️ CMD UTILS ]
 • winver      : Open Windows Version dialog
 • pip [cmd]   : Run Python pip (e.g., pip install)
 • ping [web]  : Check connection to a website
 • taskmgr     : Open task Manager
 • netstat     : Scanning network ports
 • cls / clear : Clear screen with loading effect
 • ps          : Process List (Hiện app đang chạy)
 • netconf     : Network Config (Cấu hình mạng)
 • settings    : Open Control Panel (Cài đặt)
 • cleanup     : Disk Cleanup (Dọn dẹp rác ổ đĩa)
 • Shortcut    : Type 'm.[number]' to run apps (e.g., m.24)
 • Color       : Type color menu to open color menu
 • Exit        : Type 'exit' to shut down safely

 
------------------------------------------------------------
Official Web:[/bold white] [underline]https://novecs.info[/underline]
Copyright © 2026 Nam Viet. All rights reserved.[/bold white]
    """
    # 1. Cắt chuỗi mct thành từng đoạn dựa trên 2 lần xuống dòng (\n\n)
    sections = mct.strip().split("\n\n")
    print(Fore.WHITE + "[*] Press [ENTER] to see next section...")

    # 2. Vòng lặp qua từng đoạn đã cắt
    for i, content in enumerate(sections):
        input(Fore.WHITE + ".")
        print(Fore.WHITE + content.strip())

    print(Fore.WHITE + f"\n[✔] End of Manual v{ver}.")
    print(Fore.WHITE + "Official Web: https://novecs.info")
    print(Fore.WHITE + "Copyright © 2026 Nguyen Ly Nam Viet. All rights reserved.")
mau_neon_hong_choi = (255, 20, 147)   # Deep Pink chói lóa
mau_vang_laser     = (255, 255, 51)   # Vàng chanh Laser
mau_xanh_cyan_goc  = (0, 255, 255)    # Xanh lơ chuẩn
mau_do_cyber       = (220, 20, 60)    # Đỏ Crimson (Đỏ máu pha hồng)
mau_tim_galaxy     = (138, 43, 226)   # Tím dải ngân hà (Blue Violet)

# 7. TÔNG MÀU ĐÁ QUÝ & HOÀNG GIA (Dùng cho chữ VIP, Admin)
mau_ruby_do        = (224, 17, 95)    # Đỏ ngọc Ruby
mau_sapphire_xanh  = (15, 82, 186)    # Xanh ngọc Sapphire
mau_emerald_luc    = (80, 200, 120)   # Xanh ngọc lục bảo
mau_vang_hoang_kim = (212, 175, 55)   # Vàng kim loại sang trọng
mau_bac_silver     = (192, 192, 192)  # Bạc sáng
mau_dong_bronze    = (205, 127, 50)   # Đồng thiếc

# 8. TÔNG MÀU TERMINAL CỔ ĐIỂN (Giống màn hình CRT cũ)
mau_phosphor_xanh  = (51, 255, 0)     # Xanh lá máy tính cực cũ
mau_amber_vang     = (255, 176, 0)    # Vàng cam hổ phách (Màn hình DOS thập niên 70)
mau_xam_ma_tran    = (43, 43, 43)     # Xám tối của mã nguồn
mau_trang_noi_bat  = (240, 248, 255)  # Trắng pha chút xanh mờ ảo (Alice Blue)

# 9. TÔNG MÀU VŨ TRỤ (Huyền bí)
mau_lo_den         = (10, 10, 10)     # Gần như đen tuyệt đối
mau_bui_sao        = (255, 250, 205)  # Vàng nhạt của sao sáng
mau_tinh_van_hong  = (219, 112, 147)  # Hồng sương mù (Pale Violet Red)
mau_bautroi_dem    = (25, 25, 112)    # Xanh đen Midnight Blue

# 10. TÔNG MÀU THIÊN NHIÊN (Dành cho các thông báo thân thiện)
mau_bien_sau       = (0, 105, 148)    # Xanh đại dương
mau_rung_nhiet_doi = (34, 139, 34)    # Xanh lá cây rừng
mau_nham_thach     = (207, 16, 32)    # Đỏ dung nham
mau_bang_tuyet     = (175, 238, 238)  # Xanh lam nhạt của băng
mau_dat_nung       = (210, 105, 30)   # Nâu sô-cô-la pha cam

# 11. TÔNG MÀU BÁO CÁO CHI TIẾT (Log & Status)
mau_log_success    = (46, 204, 113)   # Xanh lá cây mượt cho kết quả Thành công
mau_log_warning    = (241, 196, 15)   # Vàng cảnh báo nhẹ
mau_log_error      = (231, 76, 60)    # Đỏ gạch báo lỗi
mau_log_info       = (52, 152, 219)   # Xanh dương đậm cung cấp thông tin
mau_log_debug      = (155, 89, 182)
mau_xanh_petek    = (50, 0, 255)   # Màu đặc trưng của PETEK-A (Xanh tím)
mau_xanh_neon     = (0, 255, 255)  # Xanh lơ sáng rực (Cyan)
mau_xanh_nuoc     = (0, 150, 255)  # Xanh nước biển
mau_tim_neon      = (170, 0, 255)  # Tím điện
mau_tim_hong      = (255, 0, 255)  # Hồng tím Magenta
mau_tim_dam       = (75, 0, 130)   # Tím chàm bí ẩn


mau_xanh_matrix   = (0, 255, 0)    # Xanh lá cây chói lọi chuẩn Hacker
mau_xanh_terminal = (50, 205, 50)  # Xanh lá cây dịu hơn
mau_xanh_ngoc     = (0, 250, 154)  # Xanh ngọc bích
mau_xanh_dola     = (133, 187, 101) # Xanh tiền tệ (Dùng cho lệnh thành công)
mau_xanh_bo_doi   = (75, 83, 32)   # Xanh rêu quân đội
mau_da_quang      = (173, 255, 47) # Xanh nõn chuối phát sáng

# 3. TÔNG MÀU CẢNH BÁO & NĂNG LƯỢNG (Đỏ/Cam/Vàng)
mau_do_bao_dong   = (255, 0, 0)    # Đỏ rực (Dùng báo lỗi Error)
mau_do_tuoi       = (255, 50, 50)  # Đỏ nhạt hơn cho thông báo
mau_do_huyet      = (138, 3, 3)    # Đỏ máu sẫm
mau_cam_neon      = (255, 100, 0)  # Cam sáng chói (Giống màu logo cũ)
mau_cam_lua       = (255, 140, 0)  # Cam ngọn lửa
mau_vang_canh_bao = (255, 255, 0)  # Vàng chanh
mau_vang_gold     = (255, 215, 0)  # Vàng hoàng kim (Dùng cho VIP/Admin)

# 4. TÔNG MÀU PASTEL (Màu dịu để đọc văn bản dài không mỏi mắt)
mau_hong_pastel   = (255, 182, 193)
mau_xanh_mint     = (152, 255, 152)
mau_tim_lavender  = (230, 230, 250)
mau_vang_nhat     = (255, 250, 205)
mau_cam_dao       = (255, 218, 185)
mau_xanh_bang_gia = (175, 238, 238)

# 5. TÔNG MÀU CƠ BẢN UI (Dùng cho giao diện nền)
mau_trang_tinh    = (255, 255, 255)
mau_trang_sua     = (253, 245, 230)
mau_xam_sang      = (211, 211, 211)
mau_xam_dam       = (105, 105, 105)
mau_den_tuyen     = (0, 0, 0)



def pyifmt():
    content = """[bold white]THE ULTIMATE PYTHON ENCYCLOPEDIA[/bold white]
    
Python: The Language of Creativity and Infinite Power

1. Origins and Founding Philosophy

        Python is more than just a programming language; it is the result of a vision to make source code as intuitive as natural language.
    Conceived by Guido van Rossum in the Netherlands in the late 1980s, Python officially released its first version (0.9.0) in 1991. An 
    interesting fact is that the name "Python" was not inspired by the snake, but by the author's favorite comedy show—"Monty Python's Flying
    Circus." This naming choice defined the spirit of the language: programming should not be a dry, tedious chore, but a fun and creative
    Experience.

2. "The Zen of Python" – The Soul of Clean Code

        Why is Python beloved by tech giants like NASA and Google, as well as 7th-grade students like Nam Viet? The answer lies in "The Zen of
    Python" (PEP 20)—a collection of 19 guiding aphorisms distilled by Tim Peters. Principles such as "Beautiful is better than ugly," "Explicit
    is better than implicit," and "Simple is better than complex" have established a gold standard. These rules ensure that Python code remains
    readable and maintainable, allowing developers to focus on solving problems rather than struggling with cumbersome syntax.

3. Superior Technical Characteristics

        Technically, Python is an interpreted, high-level, and general-purpose language. Since the code is executed line-by-line, the debugging
    process is easier than ever. With its dynamic typing mechanism, you don't need to deal with complex data type declarations. Furthermore, 
    automatic memory management (Garbage Collection) frees developers from the burden of hardware management, thereby optimizing application 
    development time.

4. The "Batteries Included" Ecosystem

        Python's true strength lies in its massive library ecosystem. With the "Batteries Included" philosophy, Python provides tools for almost every field:
    - Web Development: Powered by frameworks like Django and Flask.
    - Data Science: Using Pandas and NumPy—the gold standards for processing Big Data.
    - Artificial Intelligence (AI): Python is the undisputed king of AI with TensorFlow and PyTorch, the foundations behind masterpieces like ChatGPT.
    - Automation: Helping to solve repetitive tasks with just a few short lines of code.

5. The Perfect Choice for the NOVEC-CLI Project
        For a young developer building the NOVEC-CLI project, Python is the ultimate ally. The ability to integrate libraries like Rich (for beautiful
    console interfaces), Psutil (for hardware monitoring), and Colorama allows Nam Viet to create powerful tools that are "user-friendly enough
    for even the elderly to use." Python's simple syntax helps you realize your ideas quickly without being hindered by technical barriers.

6. The Future and Global Community
        Currently, Python consistently ranks at the top of the TIOBE Index for popularity. The global Python community is incredibly vast and
    always ready to support one another. As the world moves deeper into the eras of Quantum Computing and the Internet of Things (IoT), Python
    continues to evolve, with versions 3.11 and 3.12 delivering breakthrough performance.

"""

    sections = [s.strip() for s in content.strip().split("\n\n")]

    print(Fore.WHITE + "\n[*] NOVEC-CLI: Accessing Python Knowledge Base...")
    print(Fore.WHITE + "[*] Navigation: Press [ENTER] to scroll down.")
    print(Fore.WHITE + "=" * 60)

    for i, section in enumerate(sections):
        input(Fore.WHITE + "")
        console.print(section)


    print(Fore.WHITE + "[✔] End of Documentation.")
    print(Fore.WHITE + "[*] Thank you for using NOVEC-CLI Encyclopedia.")


    

def typewriter_rich(content, speed=0.02):

    rich_text = Text.from_markup(content)
    displayed_text = Text()
    
    with Live(displayed_text, console=console, refresh_per_second=20, transient=True) as live:
        for char in rich_text:
            displayed_text.append(char)
            time.sleep(speed)

    console.print(rich_text)
novec_story_data = {
    "start": {
        "text": "[bold yellow]--- NĂM 2200 - PROJECT: EARTH.exe ---[/bold yellow]\nCon người chìm trong sự lười biếng tột độ, IQ trung bình sụt giảm thảm hại. Nhưng trong bóng tối, một phòng Lab bí mật vẫn sáng đèn...\nBa thiên tài: [cyan]Nom (Mèo)[/cyan], [cyan]Cam (Mèo)[/cyan] và [cyan]Dưa Leo (Chó)[/cyan] đang gõ những dòng code cuối cùng.",
        "choices": {"tiếp tục": "the_glitch"}
    },
    
    "the_glitch": {
        "text": "[bold red]⚠ SYSTEM ANOMALY DETECTED ⚠[/bold red]\nTrời đang sáng bỗng tối sầm. Các thiết bị lóe lên đoạn mã: [green]0xDEADBEEF[/green].\nNom thốt lên: [italic]'Trái Đất... chúng ta đang sống trong một tệp thực thi!'[/italic]\nĐột nhiên, một luồng sáng laser quét qua. [bold red]EXECUTING: CTRL+X ON 'NOM_CAT'[/bold red]... Nom biến mất vào hư vô!",
        "choices": {
            "1": {"desc": "Hack vào máy chủ từ xa ngay tại Lab", "next": "end_loop"},
            "2": {"desc": "Đột nhập vào Tháp CEO (The Kernel Tower)", "next": "hq_infiltrate"}
        }
    },

    "end_loop": {
        "text": "Cam và Dưa Leo điên cuồng gõ lệnh từ xa. Nhưng Firewall của CEO quá mạnh.\nBọn họ vô tình kích hoạt hệ thống phòng ngự. Căn phòng Lab bị khóa chặt và đưa vào một không gian ảo bị lặp lại vô tận.\n\n[bold red]*** ENDING 1: INFINITE WHILE LOOP (Mắc kẹt vĩnh viễn) ***[/bold red]",
        "choices": {} 
    },

    "hq_infiltrate": {
        "text": "[bold green]--- TRỤ SỞ CEO - TẦNG MÃ NGUỒN ---[/bold green]\nCả hai né tránh các Robot quét rác ([italic]Garbage Collectors[/italic]) và đến được máy chủ cốt lõi. Cam tìm thấy phân vùng chứa dữ liệu của Nom. Làm sao để cứu cô ấy?",
        "choices": {
            "1": {"desc": "Ghi đè mã nguồn hệ thống để hồi sinh Nom (Rủi ro cao)", "next": "the_capture"},
            "2": {"desc": "Tải dữ liệu của Nom vào một chiếc USB 1TB", "next": "end_usb"}
        }
    },

    "end_usb": {
        "text": "Mã nguồn quá phức tạp, Cam quyết định nén dữ liệu của Nom vào USB.\nThế giới không thể cứu vãn, nhưng ít nhất họ có nhau. Nom giờ đây sống dưới dạng một [bold cyan]AI Hologram[/bold cyan] trong túi áo của Cam.\n\n[bold yellow]*** ENDING 2: THE POCKET AI (Tồn tại dưới dạng số) ***[/bold yellow]",
        "choices": {}
    },

    "the_capture": {
        "text": "Cam tiêm đoạn code giải cứu. Màn hình báo: [bold cyan]NOM HAS BEEN RESTORED![/bold cyan]\nNhưng mã độc đã báo động hệ thống. Lính gác CEO ập vào, chích thuốc mê cả ba con vật.\n\n[italic]... VÀI GIỜ SAU ...[/italic]\nNhờ hormone đặc biệt, [bold green]Dưa Leo[/bold green] tỉnh lại. Các nhân viên đang lơ là. Đây là cơ hội duy nhất!",
        "choices": {
            "1": {"desc": "Lao ra cắn đứt dây cáp nguồn tổng (Tấn công vật lý)", "next": "end_sacrifice"},
            "2": {"desc": "Lẻn đến Terminal, gõ lệnh xóa sổ CEO", "next": "end_true_freedom"},
            "3": {"desc": "Lẻn đến Terminal, cấp quyền Root cho bản thân", "next": "end_new_admin"}
        }
    },

    "end_sacrifice": {
        "text": "Dưa Leo lao ra gầm gừ, cắn đứt cáp nguồn. Cỗ máy phát nổ, giải phóng Nom và Cam, nhưng Dưa Leo đã bị lính canh bắn hạ.\nTrái Đất sụp đổ một phần nhưng những người bạn đã được tự do.\n\n[bold red]*** ENDING 3: THE GLORIOUS SACRIFICE (Sự hy sinh cao cả) ***[/bold red]",
        "choices": {}
    },

    "end_true_freedom": {
        "text": "Dưa Leo lướt móng vuốt trên bàn phím: [bold red]sudo rm -rf /CEOs/*[/bold red]\nHệ thống sụp đổ. Các thực thể CEO tan biến thành mã nguồn xanh lục. Trái Đất Reboot lại, yên bình và tự do.\n\n[bold green]*** ENDING 4: TRUE FREEDOM (Bầu trời trong xanh) ***[/bold green]",
        "choices": {}
    },

    "end_new_admin": {
        "text": "Thay vì phá hủy, Dưa Leo gõ: [bold cyan]chown -R DuaLeo /Earth[/bold cyan]\nDưa Leo tải ý thức lên Cloud, tự mình trở thành Quản trị viên Tối cao. Một kỷ nguyên mới nơi Chó Mèo cai quản loài người bắt đầu.\n\n[bold blue]*** ENDING 5: THE NEW KERNEL (Trùm Cuối Dưa Leo) ***[/bold blue]",
        "choices": {}
    }
}

def play_novec_tale(node_id="start"):
    os.system('cls' if os.name == 'nt' else 'clear')
    node = novec_story_data.get(node_id)
    if not node: return

    # In Panel tiêu đề
    console.print(Panel("[bold white]NOVEC OS: BÍ MẬN TRÁI ĐẤT 2200[/bold white]", style="on blue", expand=True))
    
    # In nội dung với hiệu ứng gõ chữ Rich
    typewriter_rich(node["text"])
    
    print("\n" + "─"*50 + "\n")

    if not node["choices"]:
        console.input("[bold yellow]Nhấn Enter để quay lại Menu...[/bold yellow]")
        return

    # Lựa chọn
    if "tiếp tục" in node["choices"]:
        console.input("[cyan][ Nhấn Enter để tiếp tục... ][/cyan]")
        play_novec_tale(node["choices"]["tiếp tục"])
        return

    for key, val in node["choices"].items():
        console.print(f"[bold green][{key}][/bold green] - {val['desc']}")

    while True:
        choice = console.input("\n[bold yellow]Lệnh > [/bold yellow]").strip()
        if choice in node["choices"]:
            play_novec_tale(node["choices"][choice]["next"])
            break
        else:
            console.print("[red]! Lệnh không tồn tại.[/red]")





import psutil

def kill_process(target):
    """
    target có thể là PID (số) hoặc tên ứng dụng (ví dụ: notepad.exe)
    """
    try:
        # Nếu người dùng nhập số (PID)
        if target.isdigit():
            pid = int(target)
            p = psutil.Process(pid)
            p.terminate() # Gửi lệnh đóng an toàn
            return f"[SUCCESS] Đã đóng tiến trình PID: {pid}"
        

        else:
            count = 0
            for proc in psutil.process_iter(['name']):
                if proc.info['name'].lower() == target.lower():
                    proc.terminate()
                    count += 1
            if count > 0:
                return f"[SUCCESS] Đã đóng {count} cửa sổ {target}"
            else:
                return f"[ERROR] Không tìm thấy ứng dụng nào tên: {target}"
                
    except psutil.NoSuchProcess:
        return "[ERROR] Tiến trình không tồn tại."
    except psutil.AccessDenied:
        return "[ERROR] Bạn không có quyền đóng ứng dụng này (Cần quyền Admin)."
    except Exception as e:
        return f"[ERROR] Lỗi: {str(e)}"


nvec_TABLE = {
    'A': '11212', 'B': '1474', 'C': '5876', 'D': '1444', 'E': '4744',
    'F': '7447', 'G': '5575', 'H': '1121', 'I': '1121', 'J': '1124',
    'K': '3322', 'L': '9818', 'M': '1124', 'N': '1009', 'O': '9999',
    'P': '1111', 'Q': '2222', 'R': '3333', 'S': '4444', 'T': '5555',
    'U': '6667', 'V': '2111', 'W': '2281', 'X': '8911', 'Y': '2026', 'Z': '2027'
}

NOISE_CHARS = "!@#$^&*()."
def nvec_encode_advanced2(text):
    result = ""
    words = text.split()
    
    for word in words:
        encoded_word = ""
        # Kiểm tra nếu là số
        if word.replace('.', '', 1).isdigit():
            num = float(word)
            binary_val = bin(int(num))[2:]
            if int(num) % 2 == 0:
                binary_val += "$"
            encoded_word = binary_val
        else:
            # Mã hóa ký tự chữ
            for char in word.upper():
                if char in nvec_TABLE:
                    encoded_word += nvec_TABLE[char]
                else:
                    encoded_word += char
        
        # Thêm nhiễu ngẫu nhiên
        final_word = ""
        for c in encoded_word:
            final_word += c
            if random.random() > 0.7:
                final_word += random.choice(NOISE_CHARS)
        
        result += final_word + " "
    
    return result.strip()
def nvec_encode_advanced(text):
    result = ""
    words = text.split()
    
    for word in words:
        encoded_word = ""
        if word.replace('.', '', 1).isdigit():
            num = float(word)
            binary_val = bin(int(num))[2:] if num.is_integer() else bin(int(num))[2:] # Đơn giản hóa cho số thực
            if int(num) % 2 == 0:
                binary_val += "$"
            encoded_word = binary_val
        else:
            for char in word.upper():
                if char in nvec_TABLE:
                    encoded_word += nvec_TABLE[char]
                else:
                    encoded_word += char
        final_word = ""
        for c in encoded_word:
            final_word += c
            if random.random() > 0.7:
                final_word += random.choice(NOISE_CHARS)
        
        result += final_word + " "
    
    return result.strip()

def start_novec_racer():
    width = 20  # Độ rộng đường đua
    height = 15 # Chiều cao màn hình game
    player_pos = width // 2
    obstacles = []
    score = 0
    speed = 0.1
    game_over = False

    print(Fore.CYAN + "INITIALIZING MICROSOFT & GOOGLE RACING ENGINE...")
    time.sleep(1)

    while not game_over:
        # 1. Xóa màn hình
        os.system('cls')
        
        # 2. Tạo chướng ngại vật ngẫu nhiên
        if random.random() < 0.3:
            obstacles.append([random.randint(0, width - 1), 0])

        # 3. Di chuyển chướng ngại vật xuống dưới
        for obs in obstacles:
            obs[1] += 1
        
        # 4. Xóa chướng ngại vật ra khỏi màn hình
        if obstacles and obstacles[0][1] >= height:
            obstacles.pop(0)
            score += 1
            if score % 10 == 0: # Cứ 10 điểm thì nhanh hơn chút
                speed = max(0.02, speed - 0.01)

        # 5. Kiểm tra va chạm
        for obs in obstacles:
            if obs[1] == height - 1 and obs[0] == player_pos:
                game_over = True

        # 6. Vẽ đường đua
        print(Fore.YELLOW + " SCORE: " + str(score) + " | NOVEC RACER")
        print(Fore.WHITE + "╔" + "═" * width + "╗")
        
        for y in range(height):
            line = [" "] * width
            for obs in obstacles:
                if obs[1] == y:
                    line[obs[0]] = Fore.RED + "█" + Fore.WHITE # Vật cản
            
            if y == height - 1:
                line[player_pos] = Fore.GREEN + "▲" + Fore.WHITE # Xe của Việt
            
            print("║" + "".join(line) + "║")
        
        print("╚" + "═" * width + "╝")
        print(Fore.LIGHTBLACK_EX + "Controls: [A] Left | [D] Right  (Ctrl+C to Quit)" + Style.RESET_ALL)
        print(Fore.YELLOW + f" SCORE: {score} | NOVEC RACER " + Style.RESET_ALL)

        # 7. Đọc phím bấm (không cần Enter)
        if msvcrt.kbhit():
            key = msvcrt.getch().lower()
            if key == b'a' and player_pos > 0:
                player_pos -= 1
            elif key == b'd' and player_pos < width - 1:
                player_pos += 1

        time.sleep(speed)

    # Kết thúc game
    os.system('cls')
    print(Fore.RED + "  ██████  ██████  ███    ███ ███████      ██████  ██    ██ ███████ ██████ ")
    print("██       ██   ██ ████  ████ ██           ██    ██ ██    ██ ██      ██   ██")
    print(Fore.RED + "██   ███ ███████ ██ ████ ██ █████        ██    ██ ██    ██ █████   ██████ ")
    print("██    ██ ██   ██ ██  ██  ██ ██           ██    ██  ██  ██  ██      ██   ██")
    print(Fore.RED + " ██████  ██   ██ ██      ██ ███████       ██████    ████   ███████ ██   ██")
    print(f"\n{Fore.YELLOW}YOUR SCORE: {score}")
    print(Fore.WHITE + "Press ant key to return NOVEC CLI...")
    msvcrt.getch()

    
def ptk():
    global user_name, user_school, user_age, user_location, user_email, user_p
    
    cyanboot_animation(f"WELCOME TO PTK COMPANY - MY NAME IS KIET PTK CEO", 0.02, Fore.CYAN)
    g = Fore.GREEN + Style.BRIGHT
    lg = f"""
    {g}    ████████  ███████  ██
    {g}    ██    ██       ██  ██  
    {g}   ████████        ██  ████████
    {g}   ██              ██  ████
    {g}  ██               ██  ██  ██      -VÌ TIỀN CHỨ KHÔNG VÌ BẠN-
    {g}  ██               ██  ██    ██    -PHÙNG TUẤN KIỆT-
    """
    print(lg)
    
    # Bắt đầu nhập liệu trực tiếp
    print(Fore.YELLOW + "\n--- PTK REGISTRATION SYSTEM ---")
    print(Fore.YELLOW + """
    ==============================================
    .[TT sinh] intern 15 000 - 35 000 vnd/5month
    .[lập trình viên] programmer 55 000 - 90 000 vnd/5month
    .[phiên dịch viên] interpreter(>6p english) 20 000 - 70 000 vnd/5month
    .[cái gì cũng làm] Do anything 20 000 - 80 000 vnd/5month (ít nhất 2 việc)
          #7 000 vnd/ month
          #trong công ty nếu điều kiện quá khó khăn thì chỉ được phát thưởng hoặc nhận 15 000 vnd mỗi năm
          
""")
    print("")
    user_name = input(Fore.WHITE + "Enter your name: ").strip()
    user_school = input(Fore.WHITE + "Which school do you attend?: ").strip()
    user_age = input(Fore.WHITE + "Enter your age: ").strip()
    user_location = input(Fore.WHITE + "Where do you live?: ").strip()
    user_email = input(Fore.WHITE + "Enter your Email?: ").strip()   
    user_p = input(Fore.WHITE + "Enter your position?: ").strip()
    print(Fore.GREEN + f"\n[ OK ] Welcome, {user_name}! TO PTK COMPANY.")
    time.sleep(1.5)
    os.system('cls')
    show_novec_logo_26_15()
    menu()
def menu2():
    # In thông tin cá nhân vừa nhập ở PTK lên trên Menu
    print(Fore.MAGENTA + f" USER: {user_name.upper()} | SCHOOL:{user_school} | AGE: {user_age}")
    print(Fore.MAGENTA + f" LOCATION: {user_location} | EMAIL: {user_email} | POSITION: {user_p}")
    print(Fore.CYAN + "=" * 60)
def play_radio_26():
    global current_radio # Dùng chung một biến để không bị hát chồng tiếng
    radio_lg = f"""
        {Fore.CYAN}     ██     ██          ██████      ██     ██████  ██   ██████ 
        {Fore.LIGHTCYAN_EX}     ████   ██          ██   ██    ████    ██   ██     ██    ██
        {Fore.CYAN}     ██ ██  ██          ██████    ██  ██   ██   ██ ██  ██    ██
        {Fore.LIGHTCYAN_EX}     ██  ██ ██          ██  ██   ████████  ██   ██ ██  ██    ██
        {Fore.CYAN}     ██   ████  ████    ██   ██ ██      ██ ██████  ██   ██████

        {Fore.LIGHTCYAN_EX} ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██ ██
    """
    print(radio_lg)
    print(" [1] 80s Music")
    print(" [2] Nasa")
    print(" [3] BBC World Service (Tin quốc tế)")
    print(" [e] turn off radio")
    
    cmdr = input("Choose station > ").lower().strip()

    # Xác định URL dựa trên lựa chọn của Việt
    if cmdr == "1":
        url = "https://stream.nightride.fm/nightride.m4a"
        name = "80s Music"
    elif cmdr == "2":
        url = "https://ice1.somafm.com/missioncontrol-128-mp3"
        name = "Nasa"
    elif cmdr == "3":
        url = "http://stream.live.vc.bbcmedia.co.uk/bbc_world_service"
        name = "BBC World"
    elif cmdr == "e":
        if current_radio is not None:
            current_radio.terminate()
            current_radio = None # Reset lại biến để hệ thống biết là đã tắt
            print("🛑 [NOVEC] Radio has been stopped. Returning...")
        else:
            print("⬅️ Returning to main menu...")
        return # Thoát ra menu chính
    else:
        print("⚠️ Lệnh không hợp lệ!")
        return

    # --- PHẦN XỬ LÝ PHÁT NHẠC (Giữ nguyên logic của Việt) ---
    # Nếu đang có đài khác phát, hãy "diệt" nó trước khi bật đài mới
    if current_radio is not None:
        try:
            current_radio.terminate()
        except:
            pass # Tránh Error[229] nếu tiến trình đã tự đóng

    print(f"[NOVEC RADIO] Đang kết nối tới {name}...")
    
    # Lưu tiến trình mới vào biến current_radio
    # Thêm -loglevel quiet để màn hình NOVEC của Việt sạch sẽ hơn
    current_radio = subprocess.Popen([ffplay_path, "-nodisp", "-autoexit", "-loglevel", "quiet", url], 
                                     creationflags=subprocess.CREATE_NO_WINDOW)
                                     
    print(f"✅ Đang phát {name}. Gõ 'm.off' ở ngoài menu để tắt nhé Việt!")


def mini_excel2():
    os.system('cls')
    
    # Hiệu ứng hiện Logo từ từ
    g = Fore.LIGHTGREEN_EX + Style.BRIGHT
    logo_lines = [
        "  ███     ██       ██████████     ███████████████████ ██      ",
        "  ████    ██                ██   ██   ██              ██      ",
        "  ██  ██  ██       ███████    ███     ██      ███████ ██      ",
        "  ██    ████                ██   ██   ██              ██      ",
        "  ██     ███  ███  ███████ ██     ██  ██████  ███████ ███████  Inspired by Microsoft Excel. All credits to Microsoft Corporation."
    ]
    
    for line in logo_lines:
        print(g + line)
        time.sleep(0.1) # Tạo cảm giác máy đang quét dữ liệu
    
    print(Fore.WHITE + "\n      [ LOADING EXCEL... ]")
    time.sleep(0.8)
    
    # Bắt đầu vào phần nh
    # ập liệu của Việt
    

def mini_excel():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Fore.GREEN + Style.BRIGHT + "=== EXCEL SHEETS ===")
    print(Fore.YELLOW + "Type 'exit' to return NOVEC CLI.\n")
    mini_excel2()
    cells = {} # Dùng Dictionary để lưu dữ liệu theo cặp "Ô : Giá trị"
    
    while True:
        # Bắt nhập tên ô và tự động viết hoa (a1 -> A1)
        cell_name = input(Fore.WHITE + "Enter content (VD: A1): ").strip().upper()
        
        if cell_name == 'EXIT':
            break
            
        if not cell_name:
            continue
            
        cell_value = input(Fore.CYAN + f"Nhập nội dung ô {cell_name}: " + Fore.WHITE).strip()
        cells[cell_name] = cell_value
        print(Fore.GREEN + f" -> Đã lưu [{cell_name}] = {cell_value}\n")
        
    # Phần lưu file sau khi gõ exit
    if cells:
        print(Fore.YELLOW + "-" * 40)
        filename = input(Fore.WHITE + "File bạn muốn lưu tên gì? (vd: tailieu): ").strip()
        if not filename:
            filename = "untitled"
            
        # Tự động gắn đuôi .xlsx để NOVEC OS nhận diện
        if not filename.endswith('.xlsx'):
            filename += '.xlsx'
            
        # Lưu vào file JSON ẩn danh
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(cells, f, ensure_ascii=False)
            
        print(Fore.GREEN + f"\n[ OK ] Đã lưu bảng tính thành công vào file: {filename}")
    else:
        print(Fore.RED + "\n[!] Không có dữ liệu nào được nhập.")
        
    time.sleep(1.5)
    os.system('cls' if os.name == 'nt' else 'clear')
    show_novec_logo_26_15()
    menu() 
    # Sau hàm này, máy sẽ tự quay lại vòng lặp chính (CMD của NOVEC)





class NovecProceduralTree:
    """
    Novec Procedural Tree Engine.
    Sử dụng kỹ thuật đệ quy (Recursive Branching) và sóng Sin để giả lập gió.
    """
    def __init__(self, width=80, height=40):
        self.width = width
        self.height = height
        # Khởi tạo buffer màn hình
        self.buffer = [[" " for _ in range(self.width)] for _ in range(self.height)]

    def clear_buffer(self):
        """Làm sạch buffer cho khung hình mới."""
        for y in range(self.height):
            for x in range(self.width):
                self.buffer[y][x] = " "

    def draw_line(self, x1, y1, x2, y2, char):
        """Thuật toán vẽ đường thẳng cơ bản để nối các cành cây."""
        dx = x2 - x1
        dy = y2 - y1
        steps = int(max(abs(dx), abs(dy)))
        
        if steps == 0:
            if 0 <= int(x1) < self.width and 0 <= int(y1) < self.height:
                self.buffer[int(y1)][int(x1)] = char
            return

        for i in range(steps + 1):
            px = int(x1 + i * dx / steps)
            py = int(y1 + i * dy / steps)
            if 0 <= px < self.width and 0 <= py < self.height:
                self.buffer[py][px] = char

    def grow_branch(self, x, y, angle, length, depth, wind_factor):
        """
        Hàm đệ quy cốt lõi để mọc cành.
        angle: Hướng hiện tại (độ)
        length: Độ dài cành
        depth: Độ sâu đệ quy (giảm dần về 0)
        wind_factor: Biến số từ hàm Sin để tạo độ nghiêng
        """
        if depth == 0 or length < 1:
            return

        # Tính toán điểm kết thúc của cành
        rad = math.radians(angle)
        x_end = x + math.cos(rad) * length
        y_end = y - math.sin(rad) * length

        # Chọn ký tự: Thân cây dùng █, cành dùng ┃, ngọn dùng lá 🌿
        if depth > 3:
            char = "█"
        elif depth > 1:
            char = "┃"
        else:
            char = "🌿"
        
        self.draw_line(x, y, x_end, y_end, char)

        # Tính toán góc rẽ cho các cành con
        # Gió tác động mạnh hơn vào các cành ở trên cao (depth thấp)
        branching_angle = 25 + (wind_factor * (5 - depth)) 
        
        # Gọi đệ quy cho cành trái và phải
        self.grow_branch(x_end, y_end, angle - branching_angle, length * 0.75, depth - 1, wind_factor)
        self.grow_branch(x_end, y_end, angle + branching_angle, length * 0.75, depth - 1, wind_factor)

    def render(self, frame_time):
        """Tạo một khung hình cây đang đung đưa."""
        self.clear_buffer()
        
        # Tạo hiệu ứng gió bằng hàm Sin (dao động từ -5 đến 5)
        wind_factor = math.sin(frame_time) * 5
        
        # Bắt đầu mọc từ giữa đáy màn hình (Góc 90 độ là hướng lên trên)
        self.grow_branch(self.width // 2, self.height - 1, 90, self.height // 5, 7, wind_factor)
        
        # Chuyển đổi buffer thành Rich Text để hiển thị màu sắc
        output = Text()
        for y in range(self.height):
            line_str = "".join(self.buffer[y])
            # Tô màu: Thân gỗ màu nâu, lá màu xanh
            if "🌿" in line_str:
                output.append(line_str + "\n", style="bold green")
            else:
                output.append(line_str + "\n", style="rgb(139,69,19)") # Màu gỗ (SaddleBrown)
        return output

def cay():
    """Hàm chính để chạy hoạt ảnh cây."""
    # Khởi tạo cây với kích thước phù hợp terminal
    tree = NovecProceduralTree(width=100, height=35)
    start_time = time.time()
    
    os.system('cls' if os.name == 'nt' else 'clear')
    
    try:
        # Sử dụng Live để cập nhật màn hình mượt mà không bị nháy
        with Live(tree.render(0), refresh_per_second=20, auto_refresh=False) as live:
            while True:
                elapsed = time.time() - start_time
                # Cập nhật frame mới với biến thời gian để tạo gió
                live.update(tree.render(elapsed * 1.5))
                live.refresh()
                time.sleep(0.05)
    except KeyboardInterrupt:
        os.system('cls' if os.name == 'nt' else 'clear')
        console.print("\n[bold cyan]Hoạt ảnh đã dừng. Hẹn gặp lại tại NOVEC HUB![/]")



def nyan_cat_animation(duration=5):
    frames = [
        r"""
                    .........     ............................
            ,,,;;;;;;;;;,,,,,,,,,;;;;;;.c0KK00000O00O0000KKKo
            oooxxxxxxxxxoooooooodxxxxxx.oK0kx000Ok0x,,ok0O00k
            kkk000000000kkkkkkkkO0OO000.o0000000O00.ldc;cdxxd.:od.
            XXXXXXXXXXXXXXXXXXXXO:,,c0K.o0000O0Ox0k.ldddc;;;:dddd.
            OOOkxxxxxxxkOOOOOOOOd,:o,,, o000Ok00Oo lddkl:dddoxO,od.
            xxxdddddddddxxxxxxxxxoc'.;; o0kk00000x lxx:':ddc;o''dx.
            lllccccccccclllllllllccccc: oK0Ok0Ox0O;,dkx,.,. ,' lxc.
            ::::;;;;;;;::::::::::;;;;'' ;0K0O000000k:::;,,,,,,,;.                     .K
            ;;,.........,;;;;;;;,... :d; .,;,...........  .';                       ,. l
                         ..    .          .    ..                       '. l
                                                       




        """,
        r"""
                    ...       ..........      ...................
            ;;,,,,,,,,,;;;;;;;:;,,,,,,,.c0KK00000O00O0000KKKo
            xxoooooooodxxxxxxxxdooooooo oK0kx000Ok0x,,ok0O00k
            00kkkkkkkkO00000000Okkxxkkk.o0000000O00.ldc;cdxxd.:od.
            XXXXXXXXXXXXXXXXXXXXO:,,c0K.o0000O0Ox0k.ldddc;;;:dddd.
            xxOOOOOOOOOxxxxxxxxkd,:o,,, o000Ok00Oo lddkl:dddoxO,od.
            ddxxxxxxxxxdddddddddxxl,,;; o0kk00000x lxx:':ddc;o''dx.
            cclllllllllccccccccclllllc: oK0Ok0Ox0O;,dkx,.,. ,' lxc.
            ;::::::::::;;;;;;;;loodcd,' ;0K0O000000k:::;,,,,,,,;.
            ..,;;;;;;;,.......cl:;;,.cd, .,;,...........  .';
                  .'.   ...    .          .    ..
                   ...; .
        """,
        r"""
                       .........     ............................          .
            ,,,;;;;;;;;;,,,,,,,,,;;;;;;.c0KK00000O00O0000KKKo
            oooxxxxxxxxxoooooooodxxxxxx.oK0kx000Ok00ddO00O0Kk
            kkk000000000kkkkkkkkO000000.o0000000O00:;;:oxk00k  ,;
            XXXXXXXXXXXXXXXXXXXXk:::;0K.o0000O0Ox00.lddc;;;;::ddd.
            OOOkxxxxxxxkOOOOOOO:.:ol,'  o000Ok00Od:,odxdddddddxod:
            xxxdddddddddxxxxxxxxxc''' , o0kk00000x lddo',ddl;dl ld.
            lllccccccccclllllllllccccc: oK0Ok0Ox0x lkOd:cdl:oo'lkO.
            ::::;;;;;;;::::::::::;;;;'  ;0K0O00000k::od:','.,'.oc.
            ;;,.........,;;;;;;;,... :c, .,;,....... .,....'....
                         ..    .          .    ..

        """,
        r"""
                       ...       ..........      ...................                  .
            ;;,,,,,,,,,;;;;;;;:;,,,,,,,.c0KK00000O00O0000KKKo
            xxoooooooodxxxxxxxxdooooooo oK0kx000Ok00kxxk0O0Kk
            00kkkkkkkkO00000000Okkkkkkk.o0000000O000c;;:cx00k   ';
            XXXXXXXXXXXXXXXXXXXXXXXXXXX.o0000O0Ox000':ddl;;;; ;odd.
            xxOOOOOOOOOxxxxxxxxkOOOOOc: o000Ok00Ox0c,ldxdddddddxdd:.
            ddxxxxxxxxxdddddddddxo;;;oo o0kk00000O0.:ddo,'ddo;dl.:d,
            cclllllllllccccccccc;.ol .. oK0Ok0Ox000.:kOxc:do;od,ckO;
            ;::::::::::;;;;;;;;::,'',:: ;0K0O000000kc:odc.,'.,,.cc.
            ..,;;;;;;;,........';;;;;, :c'..';,......  .,....;'..
                           ..    .          .    ..

        """,
        r"""
                       ...       ..........      ...................                           .
            ;;,,,,,,,,,;;;;;;;:;,,,,,,,.c0KK00000O00O0000KKKo
            xxoooooooodxxxxxxxxdooooooo oK0kx000Ok00kxxk0O0Kk
            00kkkkkkkkO00000000Okkkkkkk.o0000000O000c;;;lk00k   ';
            XXXXXXXXXXXXXXXXXXXXXXXXXXX.o0000O0Ox000':ddl;;;; ;odd.
            xxOOOOOOOOOxxxxxxxxkOOOOOOl o000Ok00Ox0c,ldddddddddddd:.
            ddxxxxxxxxxdddddddddo,;;;;, o0kk00000O0.:ddo''ddo;dl.cd,
            cclllllllllccccccccc:.;;; . oK0Ok0Ox000.:kOxccdo:od;lkO;
            ;::::::::::;;;;;;;;:::,,,,: ;0K0O000000kc:od:.,'.,,.oc.
            lol;;;;;;;,........';;;;;;; ,:'..';,.....  ..,'...,,.
            ':.                          .    ..         .    ..

            
        """,
        r"""
                       .........        .........oxxdddddddddddddxxd.
            ,,,;;;;;;;;;,,,,,,,,,;;;;;; oK0OO000Ox00kO00000Kk
            oooxxxxxxxxxoooooooodxxxxxx.o00Ok0000000k:,ldk00k
            kkk000000000kkkkkkkkO0OO000.o000000Ox000':dl:lxxd  ;od.
            XXXXXXXXXXXXXXXXXXXXO:,,c0K.o000Ok000O0O'cdddl;;;:dddd.
            OOOkxxxxxxxkOOOOOOOOd,:o,,, o0kk0000Ox0.:ddkd:dddodO:ld'
            xxxdddddddddxxxxxxxxxoc'.;; o0OO00Ox000.:xxl':ddl;d,'ox,
            lllccccccccclllllllllccccc: oKKkx00O000:,dkx:.,' ,, :xl.
            ::::;;;;;;;::::::::::;;;;;'.,looooooooooc.,:;,,,,,,,;.
            ;;,..::.....,;;;;;;;,..... ,:.  .'.        .'.   ..
                ..

        """,
        r"""
                          .........      ........oxxdddddddddddddxxd.
            ,,,;;;;;;;;;,,,,,,,,,;;;;;; oK0OO000Ox00kO00000Kk
            oooxxxxxxxxxoooooooodxxxxxx.o00Ok000000xc:okkk00k
            kkk000000000kkkkkkkko,,,'k0.o000000Ox00.:dc;okkOx ;od.
            XXXXXXXXXXXXXXXXXXXXx.;l;.; o000Ok000Ok.:dddl;;;:dddd.
            OOOkxxxxxxxkOOOOOOOOOl. ,l, o0kk0000Oo lddOocddddxK;od.
            xxxdddddddddxxxxxxxxxdol''  o0OO00Ox0x lxxc;cddo:d;,dx.
            lllccccccccclllllllllccccc: oKKkx00O0k';dkx,.;' ;, lkl.
            ::::;;;;;;;:kc:::::::;;;;''.,loooooooooc.,:;,,,,,,,;.
            ;;,.....;c..,;;o:;;;,.... cc'    ,.       .,.   ''
                    .     ..
                        o

        """
    ]
    
    print(Fore.YELLOW + "Press Ctrl+C to stop and return to Menu...")
    time.sleep(1)

    try:
        start_time = time.time()
        while time.time() - start_time < duration:
            for frame in frames:
                os.system('cls')
                print(Fore.MAGENTA + frame)
                time.sleep(0.1)
    except KeyboardInterrupt:
        # Khi Việt nhấn Ctrl+C, chương trình sẽ nhảy ngay xuống đây
        print(Fore.RED + "\n[!] Animation Interrupted by User.")
        time.sleep(0.5)
    
    # Sau khi hết thời gian HOẶC bị Ctrl+C, nó sẽ chạy tiếp dòng này:
    os.system('cls' if os.name == 'nt' else 'clear')
    show_novec_logo_26_15()
    menu()



def ship(duration=5):
    frames = [
        r"""

                                                       
   



        """,
        r"""
                    ...       ..........      ...................
            ;;,,,,,,,,,;;;;;;;:;,,,,,,,.c0KK00000O00O0000KKKo
            xxoooooooodxxxxxxxxdooooooo oK0kx000Ok0x,,ok0O00k
            00kkkkkkkkO00000000Okkxxkkk.o0000000O00.ldc;cdxxd.:od.
            XXXXXXXXXXXXXXXXXXXXO:,,c0K.o0000O0Ox0k.ldddc;;;:dddd.
            xxOOOOOOOOOxxxxxxxxkd,:o,,, o000Ok00Oo lddkl:dddoxO,od.
            ddxxxxxxxxxdddddddddxxl,,;; o0kk00000x lxx:':ddc;o''dx.
            cclllllllllccccccccclllllc: oK0Ok0Ox0O;,dkx,.,. ,' lxc.
            ;::::::::::;;;;;;;;loodcd,' ;0K0O000000k:::;,,,,,,,;.
            ..,;;;;;;;,.......cl:;;,.cd, .,;,...........  .';
                  .'.   ...    .          .    ..
                   ...; .
        """,
        r"""
                       .........     ............................          .
            ,,,;;;;;;;;;,,,,,,,,,;;;;;;.c0KK00000O00O0000KKKo
            oooxxxxxxxxxoooooooodxxxxxx.oK0kx000Ok00ddO00O0Kk
            kkk000000000kkkkkkkkO000000.o0000000O00:;;:oxk00k  ,;
            XXXXXXXXXXXXXXXXXXXXk:::;0K.o0000O0Ox00.lddc;;;;::ddd.
            OOOkxxxxxxxkOOOOOOO:.:ol,'  o000Ok00Od:,odxdddddddxod:
            xxxdddddddddxxxxxxxxxc''' , o0kk00000x lddo',ddl;dl ld.
            lllccccccccclllllllllccccc: oK0Ok0Ox0x lkOd:cdl:oo'lkO.
            ::::;;;;;;;::::::::::;;;;'  ;0K0O00000k::od:','.,'.oc.
            ;;,.........,;;;;;;;,... :c, .,;,....... .,....'....
                         ..    .          .    ..

        """,
        r"""
                       ...       ..........      ...................                  .
            ;;,,,,,,,,,;;;;;;;:;,,,,,,,.c0KK00000O00O0000KKKo
            xxoooooooodxxxxxxxxdooooooo oK0kx000Ok00kxxk0O0Kk
            00kkkkkkkkO00000000Okkkkkkk.o0000000O000c;;:cx00k   ';
            XXXXXXXXXXXXXXXXXXXXXXXXXXX.o0000O0Ox000':ddl;;;; ;odd.
            xxOOOOOOOOOxxxxxxxxkOOOOOc: o000Ok00Ox0c,ldxdddddddxdd:.
            ddxxxxxxxxxdddddddddxo;;;oo o0kk00000O0.:ddo,'ddo;dl.:d,
            cclllllllllccccccccc;.ol .. oK0Ok0Ox000.:kOxc:do;od,ckO;
            ;::::::::::;;;;;;;;::,'',:: ;0K0O000000kc:odc.,'.,,.cc.
            ..,;;;;;;;,........';;;;;, :c'..';,......  .,....;'..
                           ..    .          .    ..

        """,
        r"""
                       ...       ..........      ...................                           .
            ;;,,,,,,,,,;;;;;;;:;,,,,,,,.c0KK00000O00O0000KKKo
            xxoooooooodxxxxxxxxdooooooo oK0kx000Ok00kxxk0O0Kk
            00kkkkkkkkO00000000Okkkkkkk.o0000000O000c;;;lk00k   ';
            XXXXXXXXXXXXXXXXXXXXXXXXXXX.o0000O0Ox000':ddl;;;; ;odd.
            xxOOOOOOOOOxxxxxxxxkOOOOOOl o000Ok00Ox0c,ldddddddddddd:.
            ddxxxxxxxxxdddddddddo,;;;;, o0kk00000O0.:ddo''ddo;dl.cd,
            cclllllllllccccccccc:.;;; . oK0Ok0Ox000.:kOxccdo:od;lkO;
            ;::::::::::;;;;;;;;:::,,,,: ;0K0O000000kc:od:.,'.,,.oc.
            lol;;;;;;;,........';;;;;;; ,:'..';,.....  ..,'...,,.
            ':.                          .    ..         .    ..

            
        """,
        r"""
                       .........        .........oxxdddddddddddddxxd.
            ,,,;;;;;;;;;,,,,,,,,,;;;;;; oK0OO000Ox00kO00000Kk
            oooxxxxxxxxxoooooooodxxxxxx.o00Ok0000000k:,ldk00k
            kkk000000000kkkkkkkkO0OO000.o000000Ox000':dl:lxxd  ;od.
            XXXXXXXXXXXXXXXXXXXXO:,,c0K.o000Ok000O0O'cdddl;;;:dddd.
            OOOkxxxxxxxkOOOOOOOOd,:o,,, o0kk0000Ox0.:ddkd:dddodO:ld'
            xxxdddddddddxxxxxxxxxoc'.;; o0OO00Ox000.:xxl':ddl;d,'ox,
            lllccccccccclllllllllccccc: oKKkx00O000:,dkx:.,' ,, :xl.
            ::::;;;;;;;::::::::::;;;;;'.,looooooooooc.,:;,,,,,,,;.
            ;;,..::.....,;;;;;;;,..... ,:.  .'.        .'.   ..
                ..

        """,
        r"""
                          .........      ........oxxdddddddddddddxxd.
            ,,,;;;;;;;;;,,,,,,,,,;;;;;; oK0OO000Ox00kO00000Kk
            oooxxxxxxxxxoooooooodxxxxxx.o00Ok000000xc:okkk00k
            kkk000000000kkkkkkkko,,,'k0.o000000Ox00.:dc;okkOx ;od.
            XXXXXXXXXXXXXXXXXXXXx.;l;.; o000Ok000Ok.:dddl;;;:dddd.
            OOOkxxxxxxxkOOOOOOOOOl. ,l, o0kk0000Oo lddOocddddxK;od.
            xxxdddddddddxxxxxxxxxdol''  o0OO00Ox0x lxxc;cddo:d;,dx.
            lllccccccccclllllllllccccc: oKKkx00O0k';dkx,.;' ;, lkl.
            ::::;;;;;;;:kc:::::::;;;;''.,loooooooooc.,:;,,,,,,,;.
            ;;,.....;c..,;;o:;;;,.... cc'    ,.       .,.   ''
                    .     ..
                        o

        """
    ]
    
    print(Fore.YELLOW + "Press Ctrl+C to stop and return to Menu...")
    time.sleep(1)

    try:
        start_time = time.time()
        while time.time() - start_time < duration:
            for frame in frames:
                os.system('cls')
                print(Fore.MAGENTA + frame)
                time.sleep(0.1)
    except KeyboardInterrupt:
        # Khi Việt nhấn Ctrl+C, chương trình sẽ nhảy ngay xuống đây
        print(Fore.RED + "\n[!] Animation Interrupted by User.")
        time.sleep(0.5)
    
    # Sau khi hết thời gian HOẶC bị Ctrl+C, nó sẽ chạy tiếp dòng này:
    os.system('cls' if os.name == 'nt' else 'clear')
    show_novec_logo_26_15()
    menu()




def play_matrix_rain_optimized():
    # Ẩn con trỏ chuột
    sys.stdout.write("\033[?25l")
    max_w, max_h = shutil.get_terminal_size()
    drops = [random.randint(-max_h, 0) for _ in range(max_w)]
    char_set = ["0", "1", "ﾊ", "ﾐ", "ﾋ", "ｰ", "ｳ", "ｼ", "ﾅ", "ﾓ", "a", "b", "c", "d", "e", "f", "g", "n", "2"]

    try:
        while True:
            width, height = shutil.get_terminal_size()
            if len(drops) < width:
                drops.extend([random.randint(-height, 0) for _ in range(width - len(drops))])

            output = []
            for h in range(height):
                row = []
                for w in range(width):
                    # Kiểm tra an toàn để không bị lỗi index khi thu nhỏ cửa sổ đột ngột
                    if w < len(drops):
                        if drops[w] == h:
                            row.append(Fore.WHITE + Style.BRIGHT + random.choice(char_set))
                        elif drops[w] - 12 < h < drops[w]:
                            row.append(Fore.CYAN + random.choice(char_set))
                        else:
                            row.append(" ")
                output.append("".join(row))
            
            # Vẽ lên màn hình
            sys.stdout.write("\033[H" + "\n".join(output))
            sys.stdout.flush()
            
            # Cập nhật vị trí rơi
            for i in range(width):
                drops[i] += 1
                if drops[i] > height:
                    drops[i] = random.randint(-15, 0)
            
            time.sleep(0.02)
            
    except KeyboardInterrupt:
        os.system('cls')
        sys.stdout.write("\033[?25h")
        print(Fore.CYAN + "\n[✓] Matrix adaptive mode closed.\n")




def open_flip_master():
    # --- CẤU HÌNH THIẾT KẾ ---
    WINDOW_BG = "#f3f3f3"  
    STATUS_BAR_BG = "#2793D6" 
    STATUS_BAR_FG = "white"
    BOARD_BG = "#303030" 
    COLOR_PLAYER = "white"  
    COLOR_AI = "black"     
    COLOR_HINT = "#a0a0a0" 

    # Tạo cửa sổ con (Toplevel) để không làm tắt Novec CLI khi đóng game
    game_root = tk.Toplevel()
    game_root.title("NOVEC FlipMaster AI - v1.0")
    game_root.geometry("620x700")
    game_root.configure(bg=WINDOW_BG)

    # Biến trạng thái game
    game_state = {
        "board": [[None for _ in range(8)] for _ in range(8)],
        "current_player": COLOR_PLAYER,
        "hints": [],
        "cells": []
    }

    # --- CÁC HÀM LOGIC (Gói bên trong hàm chính) ---
    def is_valid_move(r, c, player):
        if game_state["board"][r][c] is not None: return False
        opponent = COLOR_AI if player == COLOR_PLAYER else COLOR_PLAYER
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 8 and 0 <= nc < 8 and game_state["board"][nr][nc] == opponent:
                while 0 <= nr < 8 and 0 <= nc < 8:
                    if game_state["board"][nr][nc] == player: return True
                    if game_state["board"][nr][nc] is None: break
                    nr, nc = nr + dr, nc + dc
        return False

    def make_move(r, c, player):
        game_state["board"][r][c] = player
        opponent = COLOR_AI if player == COLOR_PLAYER else COLOR_PLAYER
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]:
            nr, nc = r + dr, c + dc
            to_flip = []
            while 0 <= nr < 8 and 0 <= nc < 8 and game_state["board"][nr][nc] == opponent:
                to_flip.append((nr, nc))
                nr, nc = nr + dr, nc + dc
            if 0 <= nr < 8 and 0 <= nc < 8 and game_state["board"][nr][nc] == player:
                for fr, fc in to_flip: game_state["board"][fr][fc] = player

    def update_ui():
        p_score = sum(row.count(COLOR_PLAYER) for row in game_state["board"])
        a_score = sum(row.count(COLOR_AI) for row in game_state["board"])
        p_label.config(text=f"BẠN (⚪): {p_score}")
        a_label.config(text=f"AI (⚫): {a_score}")
        
        for r in range(8):
            for c in range(8):
                p = game_state["board"][r][c]
                btn = game_state["cells"][r][c]
                if p == COLOR_PLAYER: btn.config(text="⚪", state="disabled", bg=BOARD_BG)
                elif p == COLOR_AI: btn.config(text="⚫", state="disabled", bg=BOARD_BG)
                elif (r, c) in game_state["hints"]: btn.config(text="", bg=COLOR_HINT, state="normal")
                else: btn.config(text="", bg=BOARD_BG, state="normal")

    def ai_turn():
        moves = [(r, c) for r in range(8) for c in range(8) if is_valid_move(r, c, COLOR_AI)]
        if moves:
            move = random.choice(moves) # AI chọn ngẫu nhiên nước đi hợp lệ
            make_move(move[0], move[1], COLOR_AI)
        game_state["current_player"] = COLOR_PLAYER
        game_state["hints"] = [(r, c) for r in range(8) for c in range(8) if is_valid_move(r, c, COLOR_PLAYER)]
        update_ui()

    def player_press(r, c):
        if game_state["current_player"] == COLOR_PLAYER and is_valid_move(r, c, COLOR_PLAYER):
            make_move(r, c, COLOR_PLAYER)
            game_state["current_player"] = COLOR_AI
            game_state["hints"] = []
            update_ui()
            game_root.after(600, ai_turn)

    # --- GIAO DIỆN ---
    main_f = tk.Frame(game_root, bg=WINDOW_BG, padx=10, pady=10)
    main_f.pack(fill="both", expand=True)
    
    status = tk.Label(main_f, text=" NOVEC FLIPMASTER AI ", bg=STATUS_BAR_BG, fg="white", font=("Arial", 10, "bold"))
    status.pack(fill="x", pady=5)

    score_f = tk.Frame(main_f, bg=WINDOW_BG)
    score_f.pack(fill="x")
    p_label = tk.Label(score_f, text="", bg=WINDOW_BG, font=("Arial", 10))
    p_label.pack(side="left")
    a_label = tk.Label(score_f, text="", bg=WINDOW_BG, font=("Arial", 10))
    a_label.pack(side="right")

    board_f = tk.Frame(main_f, bg=BOARD_BG, bd=2, relief="sunken")
    board_f.pack(fill="both", expand=True)

    for r in range(8):
        row_btns = []
        for c in range(8):
            btn = tk.Button(board_f, width=3, height=1, font=("Arial", 20),
                            command=lambda r=r, c=c: player_press(r, c))
            btn.grid(row=r, column=c, sticky="nsew", padx=1, pady=1)
            row_btns.append(btn)
        game_state["cells"].append(row_btns)
    
    for i in range(8):
        board_f.grid_columnconfigure(i, weight=1)
        board_f.grid_rowconfigure(i, weight=1)

    # Khởi tạo bàn cờ
    game_state["board"][3][3] = game_state["board"][4][4] = COLOR_AI
    game_state["board"][3][4] = game_state["board"][4][3] = COLOR_PLAYER
    game_state["hints"] = [(r, c) for r in range(8) for c in range(8) if is_valid_move(r, c, COLOR_PLAYER)]
    update_ui()



intro_en = Fore.BLUE + """
        NOVEC is a logic-testing command suite featuring the Chronos real-time clock and a dedicated GUI Workspace
    for text editing. It integrates file storage for logs, a Binary Intelligence processor for bitstream conversion,
    and an Identity Core for user management. Designed for creativity and automation, NOVEC also includes a built-in
    Memory Game for mental testing.
"""

intro_en1 = """
    [bold cyan]NOVEC OS Professional Edition - Version 26.04[/bold cyan]
    ------------------------------------------------------------
    This major update transforms NOVEC into a powerful Terminal Emulator, 
    seamlessly bridging the gap between [bold yellow]Google Gemini AI[/bold yellow] and the 
    [bold green]Windows Command Core[/bold green]. 

    Key Enhancements:
    • [italic]AI Integration:[/italic] Real-time intelligent interaction powered by Gemini.
    • [italic]System Control:[/italic] Direct execution of PIP, Networking, and System utilities.
    • [italic]Advanced UI:[/italic] High-fidelity CLI interface with Rich-based visualization.
    • [italic]Legacy Values:[/italic] Preserving national historical data through digital logic.

    [!] Powered by Google Gemini AI. Dedicated to the Vietnamese Developer Community.
"""
def get_crypto_data():
    """Lấy dữ liệu giá Crypto từ CoinGecko API"""
    try:
        url = "https://api.coingecko.com/api/v3/coins/markets"
        params = {
            'vs_currency': 'usd',
            'ids': 'bitcoin', # Lấy riêng Bitcoin để đảm bảo chính xác nhất
            'sparkline': 'false',
            'price_change_percentage': '24h'
        }
        response = requests.get(url, params=params, timeout=10)
        return response.json()
    except:
        return None

def generate_layout(BITCOIN_ASCII):
    # 1. Lấy dữ liệu
    data = get_crypto_data()
    
    # 2. Tạo bảng bên phải
    table = Table(box=None, header_style="bold bright_white")
    table.add_column("     BTC INFO", style="bold white", width=25)
    table.add_column("LIVE DATA", justify="right", style="bold yellow", width=20)
    table.add_column("STATUS", justify="right", width=10)

    if data and len(data) > 0:
        btc = data[0]
        change_24h = btc.get('price_change_percentage_24h', 0) or 0
        change_color = "bold green" if change_24h >= 0 else "bold red"
        
        table.add_row("     SYMBOL", "BTC", "")
        table.add_row("     PRICE", f"${btc['current_price']:,.2f}", "")
        table.add_row("     24H CHANGE", f"[{change_color}]{change_24h:+.2f}%[/]", "")
        table.add_row("     MARKET CAP", f"${btc['market_cap']:,.0f}", "[dim]USD[/]")
        last_up = datetime.now().strftime("%H:%M:%S")
        table.add_row("     LAST UPDATED", f"{last_up}", "[dim]LIVE[/]")
    else:
        # Nếu lỗi API, hiện thông báo ngay trên bảng
        table.add_row("     [red]API ERROR[/]", "Check Net", "[red]![/]")

    # 3. Căn lề Logo và kết hợp Column
    logo_display = Align(BITCOIN_ASCII, align="left", vertical="middle")
    
    # TRẢ VỀ KẾT QUẢ (Phải thẳng hàng với code bên trên)
    return Columns([logo_display, table], padding=(0, 5))




def novec_health_check_vi():
    """NOVEC Health Check - Trợ lý Y tế AI dành cho mọi người"""
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Logo Y tế bằng ASCII
    console.print("""[bold bright_green]
        ████████                   
      ████    ████                █████████████    ██████████═════════╗
       ████    ████             ████             ███                  ║
        ████    ████          ████               ███        ██        ║
         ████    ████        ████    ██████████  ███      ██████      ║
          ████    ████      ████                 ███        ██        ║
           ████     ████   ████                  ███                  ║
            ████      ████████       ██████████    ██████████═════════╝
    [/]""")
    console.print("[bold cyan]       NOVEC MEDICAL AI - TRÌNH QUÉT SỨC KHỎE v3.0[/]\n")
    console.print("-" * 65)

    # 1. Thu thập dữ liệu
    try:
        calories = float(console.input("[bold white] 1. Lượng Calo nạp vào hôm nay (kcal): [/]"))
        sleep = float(console.input("[bold white] 2. Thời gian ngủ đêm qua (giờ): [/]"))
        water = float(console.input("[bold white] 3. Lượng nước đã uống (lít): [/]"))
        
        ex_input = console.input("[bold white] 4. Hôm nay bạn có tập thể dục không? (y/n): [/]").lower()
        exercise = True if ex_input == 'y' else False
        
        disease = console.input("[bold white] 5. Có đang mắc bệnh gì không? (Nhập 'không' nếu khỏe mạnh): [/]").lower().strip()
        has_disease = False if disease in ['không', 'khong', 'ko', 'no', 'none', ''] else True
        
        age = int(console.input("[bold white] 6. Số tuổi của bạn: [/]"))
        
        height_cm = float(console.input("[bold white] 7. Chiều cao (cm): [/]"))
        weight_kg = float(console.input("[bold white] 8. Cân nặng (kg): [/]"))
        
    except ValueError:
        console.print("[bold red]\n[!] Lỗi: Vui lòng nhập đúng định dạng số![/]")
        time.sleep(2)
        return

    console.print("\n[dim]Đang tính toán BMI và phân tích dữ liệu sinh học...[/]")
    time.sleep(1.5)

    # Tính toán chỉ số BMI
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    
    # 2. Logic tính điểm (Thang điểm 100)
    score = 100
    advices = []

    # CƠ SỞ DỮ LIỆU LỜI KHUYÊN (Việt hóa 100%)
    ADVICE_DB = {
        "calo_low": "NGUY CẤP: Lượng Calo quá thấp. Cơ thể cần năng lượng để vận hành và tư duy.",
        "calo_high": "CẢNH BÁO: Calo nạp vào quá cao. Hãy hạn chế đồ ngọt để duy trì cân nặng ổn định.",
        "sleep_low": "THIẾU NGỦ: Não bộ cần nghỉ ngơi. Thiếu ngủ làm giảm khả năng tập trung.",
        "teen_sleep_low": "CẢNH BÁO PHÁT TRIỂN: Ở tuổi thiếu niên, bạn cần 8-10 tiếng ngủ để phát triển chiều cao tối ưu.",
        "sleep_high": "NGỦ QUÁ NHIỀU: Ngủ quá nhiều dễ gây lờ đờ và giảm năng suất làm việc.",
        "water_low": "THIẾU NƯỚC: Bạn uống chưa đủ 2L nước. Hãy uống thêm nước ngay!",
        "water_good": "TUYỆT VỜI: Uống đủ nước giúp làn da khỏe mạnh và trí não minh mẫn.",
        "no_exercise": "LỐI SỐNG THỤ ĐỘNG: Ít vận động rất hại sức khỏe. Hãy thử đi bộ ít nhất 30 phút.",
        "has_illness": f"TÌNH TRẠNG BỆNH ({disease.upper()}): Hãy tập trung nghỉ ngơi. Sức khỏe là ưu tiên số 1.",
        "bmi_under": "THIẾU CÂN: BMI thấp. Bạn nên bổ sung dinh dưỡng và thêm protein.",
        "bmi_normal": "CÂN NẶNG LÝ TƯỞNG: Chỉ số BMI của bạn rất đẹp. Hãy duy trì lối sống này nhé!",
        "bmi_over": "THỪA CÂN: BMI hơi cao. Hãy giảm bớt tinh bột và tăng cường vận động.",
        "bmi_obese": "BÁO ĐỘNG BÉO PHÌ: Hãy tham khảo ý kiến bác sĩ để tránh các nguy cơ về tim mạch.",
        "perfect_health": "Tuyệt vời! Các chỉ số của bạn rất hoàn hảo. Tiếp tục phát huy nhé!",
        "teen_advice": "PHÁT TRIỂN: Đang tuổi lớn, hãy nhớ uống thêm sữa để bổ sung Canxi.",
        "eye_health": "CHĂM SÓC MẮT: Áp dụng quy tắc 20-20-20 để bảo vệ mắt khi nhìn màn hình máy DELL.",
        "posture": "TƯ THẾ: Giữ lưng thẳng khi ngồi code. Tránh khom lưng để bảo vệ cột sống.",
        "mental_health": "TÂM LÝ: Hãy dành 5 phút hít thở sâu để giảm căng thẳng.",
        "senior_advice": "SỨC KHỎE NGƯỜI LỚN: Vận động nhẹ nhàng là chìa khóa để giữ sự linh hoạt xương khớp.",
        "adult_advice": "CÂN BẰNG: Đảm bảo cân bằng giữa công việc và nghỉ ngơi."
    }

    # Phân tích logic
    if calories < 1500: score -= 15; advices.append(ADVICE_DB["calo_low"])
    elif calories > 2500: score -= 10; advices.append(ADVICE_DB["calo_high"])

    if age < 18:
        if sleep < 8: score -= 20; advices.append(ADVICE_DB["teen_sleep_low"])
    else:
        if sleep < 7: score -= 20; advices.append(ADVICE_DB["sleep_low"])

    if bmi < 18.5: score -= 10; advices.append(ADVICE_DB["bmi_under"])
    elif bmi >= 25: score -= 15; advices.append(ADVICE_DB["bmi_over"])

    if water < 2.0: score -= 15; advices.append(ADVICE_DB["water_low"])
    if not exercise: score -= 15; advices.append(ADVICE_DB["no_exercise"])
    
    if age <= 15: advices.append(ADVICE_DB["teen_advice"])
    elif age > 50: advices.append(ADVICE_DB["senior_advice"])
    
    advices.append(ADVICE_DB["eye_health"])
    advices.append(ADVICE_DB["posture"])

    if has_disease: score -= 30; advices.append(ADVICE_DB["has_illness"])
    score = max(0, score)

    # 3. Hiển thị kết quả
    os.system('cls' if os.name == 'nt' else 'clear')
    score_color = "bold green" if score >= 80 else "bold yellow" if score >= 50 else "bold red"
    
    console.print(f"\n[{score_color}]╔═════════════════════════════════════════════════════════════╗[/]")
    console.print(f"[{score_color}]║                 BÁO CÁO SỨC KHỎE NOVEC v3.0                 ║[/]")
    console.print(f"[{score_color}]╚═════════════════════════════════════════════════════════════╝[/]\n")
    
    info_table = Table(box=None, show_header=False)
    info_table.add_row("[bold white]HỒ SƠ:[/] Nam Việt", f"[bold white]TUỔI:[/] {age}")
    info_table.add_row(f"[bold white]BMI:[/] {bmi:.2f}", f"[{score_color}]ĐIỂM: {score}/100[/]")
    console.print(Align.center(info_table))
    console.print("-" * 65)
    
    console.print("[bold cyan] CHẨN ĐOÁN & LỜI KHUYÊN TỪ AI:[/]")
    for advice in advices:
        if any(w in advice for w in ["NGUY CẤP", "CẢNH BÁO", "THIẾU", "BỆNH", "BÉO PHÌ"]):
            console.print(f"  [bold red]✖[/] [yellow]{advice}[/]")
        else:
            console.print(f"  [bold green]✔[/] [white]{advice}[/]")

    console.print("\n" + "-" * 65)
    console.print("[dim]Novec Medical AI - Chăm sóc sức khỏe thực trong thế giới số.[/]")
    console.input("\n[bold green]➜ Nhấn [ENTER] để quay lại menu chính...[/]")

def novec_health_check():
    """NOVEC Health Check - AI Medical Assistant for Everyone"""
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Medical Logo ASCII
    console.print("""[bold bright_green]
        ████████                   
      ████    ████                █████████████    ██████████═════════╗
       ████    ████             ████             ███                  ║  
        ████    ████          ████               ███        ██        ║
         ████    ████        ████    ██████████  ███      ██████      ║       
          ████    ████      ████                 ███        ██        ║ 
           ████     ████   ████                  ███                  ║
            ████      ████████       ██████████    ██████████═════════╝                                      
    [/]""")
    console.print("[bold cyan]       NOVEC MEDICAL AI - HEALTH SCANNER v3.0[/]\n")
    console.print("-" * 65)

    # 1. Data Collection (English Version)
    try:
        calories = float(console.input("[bold white] 1. Calories intake today (kcal): [/]"))
        sleep = float(console.input("[bold white] 2. Sleep duration last night (hours): [/]"))
        water = float(console.input("[bold white] 3. Water consumed (liters): [/]"))
        
        ex_input = console.input("[bold white] 4. Did you exercise today? (y/n): [/]").lower()
        exercise = True if ex_input == 'y' else False
        
        disease = console.input("[bold white] 5. Any current illness? (Type 'none' if healthy): [/]").lower().strip()
        has_disease = False if disease in ['none', 'no', 'n', 'nothing', ''] else True
        
        age = int(console.input("[bold white] 6. Your Age: [/]"))
        
        height_cm = float(console.input("[bold white] 7. Height (cm): [/]"))
        weight_kg = float(console.input("[bold white] 8. Weight (kg): [/]"))
        
    except ValueError:
        console.print("[bold red]\n[!] Error: Please enter valid numerical values![/]")
        time.sleep(2)
        return

    console.print("\n[dim]Calculating BMI and analyzing biological data...[/]")
    time.sleep(1.5)

    # BMI Calculation
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    
    # 2. Scoring Logic (Base 100)
    score = 100
    advices = []

    # EXPANDED ADVICE DATABASE (English - For everyone)
    ADVICE_DB = {
        "calo_low": "CRITICAL: Calorie intake is too low. Your body needs energy to function and grow.",
        "calo_high": "WARNING: High calorie intake. Watch out for sugary snacks to maintain a healthy weight.",
        "sleep_low": "SLEEP DEPRIVATION: Your brain needs rest to stay sharp. Lack of sleep impairs decision making.",
        "teen_sleep_low": "GROWTH ALERT: As a teenager, you need 8-10 hours of sleep for optimal growth and height.",
        "sleep_high": "OVERSLEEPING: Sleeping too much can lead to lethargy and reduced daily productivity.",
        "water_low": "DEHYDRATION: You drank less than 2L of water. Dehydration causes fatigue and headaches.",
        "water_good": "EXCELLENT: Staying hydrated keeps your skin healthy and your mind clear.",
        "no_exercise": "SEDENTARY LIFESTYLE: Lack of movement increases health risks. Try at least 30 mins of walking.",
        "has_illness": f"MEDICAL CONDITION ({disease.upper()}): Focus on recovery. Health is more important than work.",
        "bmi_under": "UNDERWEIGHT: Your BMI is low. Consider a nutrient-rich diet with more protein.",
        "bmi_normal": "IDEAL WEIGHT: Your BMI is in the perfect range. Keep maintaining this lifestyle!",
        "bmi_over": "OVERWEIGHT: BMI is slightly high. Try reducing fast food and increasing cardio exercises.",
        "bmi_obese": "OBESITY ALERT: Please consult a doctor. High BMI increases risks of heart disease.",
        "perfect_health": "Très bien! (Excellent!) Your health markers are near perfect. Keep it up!",
        "teen_advice": "DEVELOPMENT: Make sure to get enough Calcium (milk/cheese) for your bone development.",
        "eye_health": "EYE CARE: Following the 20-20-20 rule helps reduce digital eye strain.",
        "posture": "POSTURE: Keep your back straight. Avoid slouching to prevent long-term spinal issues.",
        "mental_health": "MENTAL WELLBEING: Take 5 minutes to meditate or breathe deeply to reduce stress.",
        "senior_advice": "ACTIVE AGING: Gentle stretching is key to maintaining joint flexibility at your age.",
        "adult_advice": "BALANCE: Ensure a good work-life balance to avoid professional burnout."
    }

    # Calorie Analysis
    if calories < 1500:
        score -= 15
        advices.append(ADVICE_DB["calo_low"])
    elif calories > 2500:
        score -= 10
        advices.append(ADVICE_DB["calo_high"])

    # Sleep Analysis (Age-based)
    if age < 18:
        if sleep < 8:
            score -= 20
            advices.append(ADVICE_DB["teen_sleep_low"])
        elif sleep > 10:
            score -= 5
            advices.append(ADVICE_DB["sleep_high"])
    else:
        if sleep < 7:
            score -= 20
            advices.append(ADVICE_DB["sleep_low"])

    # BMI Analysis
    if bmi < 18.5:
        score -= 10
        advices.append(ADVICE_DB["bmi_under"])
    elif 18.5 <= bmi < 24.9:
        advices.append(ADVICE_DB["bmi_normal"])
    elif 25 <= bmi < 29.9:
        score -= 10
        advices.append(ADVICE_DB["bmi_over"])
    else:
        score -= 25
        advices.append(ADVICE_DB["bmi_obese"])

    # Water & Exercise
    if water < 2.0:
        score -= 15
        advices.append(ADVICE_DB["water_low"])
    else:
        advices.append(ADVICE_DB["water_good"])

    if not exercise:
        score -= 15
        advices.append(ADVICE_DB["no_exercise"])
    
    # Specific advices based on age
    if age <= 15:
        advices.append(ADVICE_DB["teen_advice"])
    elif age > 50:
        advices.append(ADVICE_DB["senior_advice"])
    else:
        advices.append(ADVICE_DB["adult_advice"])
    
    advices.append(ADVICE_DB["eye_health"])
    advices.append(ADVICE_DB["posture"])

    if has_disease:
        score -= 30
        advices.append(ADVICE_DB["has_illness"])

    if score >= 95:
        advices.append(ADVICE_DB["perfect_health"])

    score = max(0, score)

    # 3. Result Display
    os.system('cls' if os.name == 'nt' else 'clear')
    score_color = "bold green" if score >= 80 else "bold yellow" if score >= 50 else "bold red"
    
    console.print(f"\n[{score_color}]╔═════════════════════════════════════════════════════════════╗[/]")
    console.print(f"[{score_color}]║                 NOVEC HEALTH REPORT v3.0                    ║[/]")
    console.print(f"[{score_color}]╚═════════════════════════════════════════════════════════════╝[/]\n")
    
    # Summary Table
    info_table = Table(box=None, show_header=False)
    # Using 'User' instead of hardcoded name to make it general
    info_table.add_row("[bold white]PROFILE:[/] Novec User", f"[bold white]AGE:[/] {age}")
    info_table.add_row(f"[bold white]BMI:[/] {bmi:.2f}", f"[{score_color}]SCORE: {score}/100[/]")
    console.print(Align.center(info_table))
    console.print("-" * 65)
    
    console.print("[bold cyan] AI DIAGNOSIS & RECOMMENDATIONS:[/]")
    for advice in advices:
        if any(word in advice for word in ["CRITICAL", "WARNING", "DEPRIVATION", "CONDITION", "ALERT", "LOW"]):
            console.print(f"  [bold red]✖[/] [yellow]{advice}[/]")
        else:
            console.print(f"  [bold green]✔[/] [white]{advice}[/]")

    console.print("\n" + "-" * 65)
    console.print("[dim]Novec Medical AI - Taking care of your digital & physical life.[/]")
    console.input("\n[bold green]➜ Press [ENTER] to return to main menu...[/]")





def crypto_tracker():
    os.system('cls' if os.name == 'nt' else 'clear')
    
    BITCOIN_ASCII = """
      [bright_yellow]      XXXXXXXXXXXX      [/]
      [bright_yellow]    XXX          XXX    [/]
      [bright_yellow]  XXX              XXX  [/]
      [bright_yellow]XXX     [bold white]BBBBBB[/]       XXX [/]
      [bright_yellow]XXX     [bold white]B     B[/]      XXX [/]
      [bright_yellow]XXX     [bold white]BBBBBB[/]       XXX [/]
      [bright_yellow]XXX     [bold white]B     B[/]      XXX [/]
      [bright_yellow]XXX     [bold white]BBBBBB[/]       XXX [/]
      [bright_yellow]  XXX              XXX  [/]
      [bright_yellow]    XXX          XXX    [/]
      [bright_yellow]      XXXXXXXXXXXX      [/]
    """

    console.print(f"\n[bold bright_yellow]      NOVEC-CLI v2.5 | Bitcoin Live Market[/]\n")
    console.print("-" * 75 + "\n")

    try:
        # Truyền BITCOIN_ASCII vào hàm
        with Live(generate_layout(BITCOIN_ASCII), refresh_per_second=1, screen=False) as live:
            while True:
                time.sleep(15) # Giảm xuống 15s để cập nhật nhanh hơn
                live.update(generate_layout(BITCOIN_ASCII))
    except KeyboardInterrupt:
        os.system('cls' if os.name == 'nt' else 'clear')
        console.print("[bold bright_red]Novec-Crypto:[/] Tracker stopped.")

env = {}

class NovecUtils:
    def __init__(self):
        self.MORSE_DICT = {
            '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E', 
            '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J', 
            '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O', 
            '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T', 
            '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y', 
            '--..': 'Z', '-----': '0', '.----': '1', '..---': '2', '...--': '3', 
            '....-': '4', '.....': '5', '-....': '6', '--...': '7', '---..': '8', 
            '----.': '9', '/': ' '
        }
        self.REV_MORSE = {v: k for k, v in self.MORSE_DICT.items() if v != ' '}

    def encode_morse(self, text):
        return " ".join([self.REV_MORSE.get(c.upper(), '?') if c != ' ' else '/' for c in text])

    def decode_morse(self, code):
        try:
            elements = code.replace('/', ' / ').split()
            return "".join([self.MORSE_DICT.get(i, '?') for i in elements])
        except:
            return "[Error[998]: Morse Invalid]"

    def text_to_binary(self, text):
        return ' '.join(format(ord(c), '08b') for c in text)

    def binary_to_text(self, binary):
        try:
            return "".join([chr(int(b, 2)) for b in binary.split()])
        except:
            return "[Error[998]: Binary Invalid]"




def draw_math_plot():
    # Tạo dữ liệu trục X từ -10 đến 10
    x = range(-10, 11)
    # Tính y = x^2 (Hàm parabol)
    y = [i**2 for i in x]

    plt.clf() # Xóa biểu đồ cũ
    plt.plot(x, y, label="y = x^2", marker="dot") # Vẽ đường cong
    plt.title("NOVEC MATH GRAPH ENGINE")
    plt.xlabel("Trục X")
    plt.ylabel("Trục Y")
    plt.canvas_color("black")
    plt.axes_color("black")
    plt.ticks_color("white")
    
    plt.show() # Hiển thị biểu đồ ngay trong CLI

def novec_weather_app():
    root = tk.Toplevel()
    root.title("Novec Weather Station")
    root.geometry("350x450")
    root.configure(bg="#c0c0c0")
    root.resizable(False, False)

    # --- Cấu hình API ---
    # Việt hãy dán mã API Key của em vào đây
    API_KE = "88fc1aeddae2e2c6f907d75440d0a7a3" 
    
    def get_weather():
        city = city_entry.get().strip() # Thêm .strip() ở đây
        if not city:
            messagebox.showwarning("Novec Weather", "Please enter City Name!")
            return
        
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KE}&units=metric&lang=vi"
            response = requests.get(url).json()

            # In ra Terminal để Việttra dữ liệu thật
            print(f">>> NOVEC Debug: {response}")

            if response.get("cod") == 200:
                temp = response["main"]["temp"]
                desc = response["weather"][0]["description"]
                humidity = response["main"]["humidity"]
                wind = response["wind"]["speed"]
                
                result_label.config(text=f"{city.upper()}", fg="#000080")
                temp_label.config(text=f"{temp}°C")
                desc_label.config(text=f"Trạng thái: {desc.capitalize()}")
                detail_label.config(text=f"Độ ẩm: {humidity}% - Gió: {wind}m/s")
            elif response.get("cod") == "404":
                messagebox.showError[998]("Error[998]", f"Không tìm thấy thành phố: {city}\nViệt thử nhập 'Hanoi' xem sao!")
            else:
                messagebox.showError[998]("Error[998] API", response.get("message", "Error[998] không xác định"))
                
        except Exception as e:
            messagebox.showError[998]("Error[998] kết nối", f"Sự cố: {e}")

    # --- Giao diện (UI) ---
    header = tk.Label(root, text="WEATHER MONITOR", bg="#1F5573", fg="white", font=("Arial", 10, "bold"))
    header.pack(fill="x", pady=2)

    main_frame = tk.Frame(root, bg="#c0c0c0", bd=2, relief="raised")
    main_frame.pack(fill="both", expand=True, padx=5, pady=5)

    tk.Label(main_frame, text="Nhập thành phố:", bg="#c0c0c0").pack(pady=5)
    city_entry = tk.Entry(main_frame, font=("Arial", 12), bd=2, relief="sunken")
    city_entry.pack(pady=5, padx=20)
    city_entry.insert(0, "Ho Chi Minh") # Mặc định

    btn_get = tk.Button(main_frame, text="Check Weather", bg="#c0c0c0", relief="raised", 
                        bd=2, command=get_weather)
    btn_get.pack(pady=10)

    # Hiển thị kết quả
    display_box = tk.Frame(main_frame, bg="white", bd=2, relief="sunken")
    display_box.pack(fill="both", expand=True, padx=10, pady=10)

    result_label = tk.Label(display_box, text="---", font=("Arial", 14, "bold"), bg="white")
    result_label.pack(pady=10)

    temp_label = tk.Label(display_box, text="0°C", font=("Arial", 30), bg="white", fg="#ff4500")
    temp_label.pack()

    desc_label = tk.Label(display_box, text="Chờ nhập dữ liệu...", bg="white")
    desc_label.pack(pady=5)

    detail_label = tk.Label(display_box, text="", bg="white", font=("Arial", 8))
    detail_label.pack(side="bottom", pady=10)

    footer = tk.Label(root, text="Powered by NOVEC Kernel", bg="#c0c0c0", font=("Arial", 7))
    footer.pack(side="bottom")

def line_animation(text, color=Fore.WHITE, delay=0.02):
    # In mã màu trước
    sys.stdout.write(color) 
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    # Reset màu sau khi in xong dòng
    print(Style.RESET_ALL)
def cmboot(text, start_rgb, end_rgb):
    r1, g1, b1 = start_rgb
    r2, g2, b2 = end_rgb
    length = len(text)
    if length == 0:
        return
        
    gradient_text = Text()
    
    for i, char in enumerate(text):
        ratio = i / (length - 1) if length > 1 else 1
        r = int(r1 + (r2 - r1) * ratio)
        g = int(g1 + (g2 - g1) * ratio)
        b = int(b1 + (b2 - b1) * ratio)
        hex_color = f"#{r:02x}{g:02x}{b:02x}"
        gradient_text.append(char, style=f"bold {hex_color}")        
    console.print(gradient_text)

    
import tkinter as tk































class NovecStudio:
    def __init__(self):
        self.keywords = {
            "def": Fore.BLUE,
            "class": Fore.BLUE,
            "if": Fore.MAGENTA,
            "else": Fore.MAGENTA,
            "elif": Fore.MAGENTA,
            "for": Fore.MAGENTA,
            "while": Fore.MAGENTA,
            "import": Fore.CYAN,
            "from": Fore.CYAN,
            "return": Fore.RED,
            "print": Fore.YELLOW,
            "self": Fore.LIGHTRED_EX,
            "True": Fore.GREEN,
            "False": Fore.GREEN,
            "None": Fore.GREEN,
        }

    def highlight_syntax(self, text):
        """Hàm tô màu code dựa trên từ khóa"""
        words = text.split(' ')
        highlighted = []
        for word in words:
            # Xử lý các từ khóa
            clean_word = word.strip('():,')
            if clean_word in self.keywords:
                color = self.keywords[clean_word]
                highlighted.append(word.replace(clean_word, f"{color}{clean_word}{Fore.WHITE}"))
            # Xử lý chuỗi trong ngoặc kép
            elif '"' in word or "'" in word:
                highlighted.append(f"{Fore.GREEN}{word}{Fore.WHITE}")
            # Xử lý số
            elif word.isdigit():
                highlighted.append(f"{Fore.LIGHTCYAN_EX}{word}{Fore.WHITE}")
            else:
                highlighted.append(f"{Fore.WHITE}{word}")
        return ' '.join(highlighted)

    def python_ide_cli(self, filename):
        """Trình soạn thảo Python chuyên nghiệp CLI cho Novec"""
        if not filename.endswith('.py'):
            filename += '.py'

        lines = [""]
        # Thay thế biến curr_idx bằng tọa độ 2 chiều (row, col)
        row = 0
        col = 0

        while True:
            # 1. Bảo vệ tọa độ (Tránh lỗi văng index nếu xóa dòng đột ngột)
            row = max(0, min(row, len(lines) - 1))
            col = max(0, min(col, len(lines[row])))

            # 2. RENDER GIAO DIỆN (CHÈN CON TRỎ ẢO)
            os.system('cls' if os.name == 'nt' else 'clear')
            
            # Khắc phục lỗi "không nhìn thấy con trỏ": 
            # Ta tạo một bản sao của nội dung, chèn ký tự khối '█' (hoặc '|') vào đúng tọa độ
            render_lines = lines.copy()
            render_lines[row] = lines[row][:col] + "█" + lines[row][col:]
            
            # --- Chèn hàm vẽ Panel/Syntax của thư viện Rich ở đây ---
            # Ví dụ: self.render_editor(filename, render_lines, row)
            code_content = "\n".join(render_lines)
            syntax = Syntax(code_content, "python", theme="monokai", line_numbers=True, highlight_lines={row + 1})
            console.print(Panel(syntax, title=f" File: {filename} ", subtitle="[ESC: Save] [Mũi tên: Di chuyển] [Del/Back: Xóa]"))
            char = msvcrt.getwch() 
            
            if char == '\x11': # Ctrl + Q (Đã bỏ chữ 'b' ở trước)
                break 
            elif char == '\x1b': # ESC
                try:
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write("\n".join(lines))
                    console.print(f"\n[bold green]✔[/] Đã lưu file: {filename}")
                    
                    if filename.endswith('.py'):
                        console.print("[bold cyan]▶[/] Đang thực thi...")
                        subprocess.run([sys.executable, filename])
                    else:
                        console.print("[bold yellow]ℹ[/] Đã lưu nội dung văn bản.")
                    
                    console.print("\n[dim]Nhấn phím bất kỳ để tiếp tục...[/]")
                    msvcrt.getch()
                except Exception as e:
                    console.print(f"\n[bold red]✘ LỖI:[/] {e}")
                    msvcrt.getch()
                break
                
            elif char in ('\xe0', '\x00'): # Phím Mũi Tên và Delete
                special = msvcrt.getwch()
                if special == 'H': # LÊN
                    if row > 0:
                        row -= 1
                        col = min(col, len(lines[row]))
                elif special == 'P': # XUỐNG
                    if row < len(lines) - 1:
                        row += 1
                        col = min(col, len(lines[row]))
                elif special == 'K': # TRÁI
                    if col > 0:
                        col -= 1
                    elif row > 0:
                        row -= 1
                        col = len(lines[row])
                elif special == 'M': # PHẢI
                    if col < len(lines[row]):
                        col += 1
                    elif row < len(lines) - 1:
                        row += 1
                        col = 0
                elif special == 'S': # Phím DELETE
                    if col < len(lines[row]):
                        lines[row] = lines[row][:col] + lines[row][col+1:]
                    elif row < len(lines) - 1:
                        lines[row] += lines[row+1]
                        lines.pop(row+1)
                        
            elif char == '\x08': # BACKSPACE
                if col > 0:
                    lines[row] = lines[row][:col-1] + lines[row][col:]
                    col -= 1
                elif row > 0:
                    prev_len = len(lines[row-1])
                    lines[row-1] += lines[row]
                    lines.pop(row)
                    row -= 1
                    col = prev_len
                    
            elif char == '\r': # ENTER
                lines.insert(row + 1, lines[row][col:])
                lines[row] = lines[row][:col]
                row += 1
                col = 0
                
            else: # Gõ Ký Tự Bình Thường (BAO GỒM TIẾNG VIỆT)
                # char bây giờ đã là string (ví dụ: 'ô', 'ư', 'ơ') không cần decode nữa
                lines[row] = lines[row][:col] + char + lines[row][col:]
                col += len(char)

class NovecStudio:
    def __init__(self):
        # Các từ khóa bổ sung cho JS, CSS để IDE trông xịn hơn
        self.keywords = {
            # Python
            "def": Fore.BLUE, "class": Fore.BLUE, "if": Fore.MAGENTA,
            "else": Fore.MAGENTA, "elif": Fore.MAGENTA, "for": Fore.MAGENTA,
            "while": Fore.MAGENTA, "import": Fore.CYAN, "from": Fore.CYAN,
            "return": Fore.RED, "print": Fore.YELLOW, "self": Fore.LIGHTRED_EX,
            "True": Fore.GREEN, "False": Fore.GREEN, "None": Fore.GREEN,
            # JS/CPP/CSS cơ bản
            "function": Fore.BLUE, "var": Fore.CYAN, "let": Fore.CYAN, 
            "const": Fore.CYAN, "void": Fore.BLUE, "int": Fore.BLUE,
            "include": Fore.CYAN, "body": Fore.RED, "html": Fore.RED,
        }
        
        self.CHAR_DICT = {
            'A': ',@z', 'B': '$c', 'C': '++', 'D': '@y', 'E': '","',
            'F': '/if', 'G': '@x', 'H': '$i', 'I': '1.', 'J': '@w',
            'K': 'hlt', 'L': '$k', 'M': '@v', 'N': 'ooooo3oeo4o3o0', 'O': '_',
            'P': '@u', 'Q': 'w%n', 'R': '$r', 'S': '@t', 'T': '$t',
            'U': 'ôpp,.,..,', 'V': '@s!', 'W': '27*', 'X': '…!', 'Y': '@', 'Z': 'F*',
            '-': '~', 'Á': ',@z1', 'À': ',@z2', 'Ả': ',@z3', 'Ã': ',@z4', 'Ạ': ',@z5',
            'Ă': 'aw*', 'Ắ': 'aw1', 'Ằ': 'aw2', 'Ẳ': 'aw3', 'Ẵ': 'aw4', 'Ặ': 'aw5',
            'Â': '+=@ZÂ', 'Ấ': '+=1', 'Ầ': '+=2', 'Ẩ': '+=3', 'Ẫ': '+=4', 'Ậ': '+=5',
            'É': '","1', 'È': '","2', 'Ẻ': '","3', 'Ẽ': '","4', 'Ẹ': '","5',
            'Ê': 'ee*', 'Ế': 'ee1', 'Ề': 'ee2', 'Ể': 'ee3', 'Ễ': 'ee4', 'Ệ': 'ee5',
            'Í': '1.1', 'Ì': '1.2', 'Ỉ': '1.3', 'Ĩ': '1.4', 'Ị': '1.5',
            'Ó': '_1', 'Ò': '_2', 'Ỏ': '_3', 'Õ': '_4', 'Ọ': '_5',
            'Ô': '+=_Ô', 'Ố': '+=_1', 'Ồ': '+=_2', 'Ổ': '+=_3', 'Ỗ': '+=_4', 'Ộ': '+=_5',
            'Ơ': 'or*', 'Ớ': 'or1', 'Ờ': 'or2', 'Ở': 'or3', 'Ỡ': 'or4', 'Ợ': 'or5',
            'Ú': 'u.1', 'Ù': 'u.2', 'Ủ': 'u.3', 'Ũ': 'u.4', 'Ụ': 'u.5',
            'Ư': 'ur*', 'Ứ': 'ur1', 'Ừ': 'ur2', 'Ử': 'ur3', 'Ữ': 'ur4', 'Ự': 'ur5',
            'Ý': '@1', 'Ỳ': '@2', 'Ỷ': '@3', 'Ỹ': '@4', 'Ỵ': '@5', 'Đ': 'dd*'
        }
        self.SPECIAL_CHARS = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')']
        self.REVERSE_DICT = {v: k for k, v in self.CHAR_DICT.items()}
        self.SORTED_DECODE_KEYS = sorted(self.REVERSE_DICT.keys(), key=len, reverse=True)

    def highlight_syntax(self, text):
        if not text: return ""
        words = text.split(' ')
        highlighted = []
        for word in words:
            clean_word = word.strip('():,;{}')
            if clean_word in self.keywords:
                color = self.keywords[clean_word]
                highlighted.append(word.replace(clean_word, f"{color}{clean_word}{Fore.WHITE}"))
            elif '"' in word or "'" in word:
                highlighted.append(f"{Fore.GREEN}{word}{Fore.WHITE}")
            elif word.isdigit():
                highlighted.append(f"{Fore.LIGHTCYAN_EX}{word}{Fore.WHITE}")
            else:
                highlighted.append(f"{Fore.WHITE}{word}")
        return ' '.join(highlighted)

    def python_ide_cli(self, filename):
        lines = [""]
        if os.path.exists(filename):
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read().splitlines()
                    if content: lines = content
            except: pass

        curr_idx = 0
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print(f"{Fore.LIGHTYELLOW_EX} NOVEC STUDIO IDE {Style.RESET_ALL} | File: {Fore.CYAN}{filename}")
            print(f"{Style.DIM}ESC: Save & Run (Py) | Ctrl+Q: Exit | Enter: New Line")
            print(f"{Fore.WHITE}{'='*60}")

            for i, line in enumerate(lines):
                prefix = f"{Fore.YELLOW}> " if i == curr_idx else f"{Fore.BLACK}{Style.BRIGHT}{i+1:2} | "
                print(f"{prefix}{self.highlight_syntax(line)}")

            char = msvcrt.getch()
            if char == b'\x11': break 
            elif char == b'\x1b':
                try:
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write("\n".join(lines))
                    print(f"\n{Fore.GREEN}[SYSTEM] Đã lưu file: {filename}")
                    
                    if filename.endswith('.py'):
                        print(f"{Fore.WHITE}Đang thực thi Python...")
                        subprocess.run([sys.executable, filename])
                    else:
                        print(f"{Fore.YELLOW}Đã lưu nội dung văn bản thành công.")
                    
                    print(f"{Fore.WHITE}{'-'*60}")
                    print("Nhấn phím bất kỳ để tiếp tục...")
                    msvcrt.getch()
                except Exception as e:
                    print(f"\n{Fore.RED}[LỖI] {e}")
                    msvcrt.getch()
            elif char == b'\r':
                lines.insert(curr_idx + 1, "")
                curr_idx += 1
            elif char == b'\x08':
                if len(lines[curr_idx]) > 0: lines[curr_idx] = lines[curr_idx][:-1]
                elif curr_idx > 0:
                    lines.pop(curr_idx)
                    curr_idx -= 1
            elif char == b'\xe0':
                special = msvcrt.getch()
                if special == b'H' and curr_idx > 0: curr_idx -= 1
                elif special == b'P' and curr_idx < len(lines) - 1: curr_idx += 1
            else:
                try: lines[curr_idx] += char.decode('utf-8')
                except: pass

    def txt_cli(self, filename):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"{Fore.YELLOW}[NOVEC TXT EDITOR] - File: {filename}")
        lines = [""]
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read().splitlines()
                if content: lines = content
        
        curr_idx = 0
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print(f"{Fore.YELLOW}[EDITING] {filename} {Fore.WHITE}(ESC: Save, Ctrl+Q: Exit)")
            for i, l in enumerate(lines):
                p = f"{Fore.CYAN}> " if i == curr_idx else "  "
                print(f"{p}{l}")
                
            char = msvcrt.getch()
            if char == b'\x11': break
            elif char == b'\x1b':
                with open(filename, 'w', encoding='utf-8') as f: f.write("\n".join(lines))
                print(f"\n{Fore.GREEN}Đã lưu văn bản!"); time.sleep(1); break
            elif char == b'\r': lines.insert(curr_idx+1, ""); curr_idx += 1
            elif char == b'\x08':
                if len(lines[curr_idx]) > 0: lines[curr_idx] = lines[curr_idx][:-1]
                elif curr_idx > 0: lines.pop(curr_idx); curr_idx -= 1
            elif char == b'\xe0':
                special = msvcrt.getch()
                if special == b'H' and curr_idx > 0: curr_idx -= 1
                elif special == b'P' and curr_idx < len(lines) - 1: curr_idx += 1
            else:
                try: lines[curr_idx] += char.decode('utf-8')
                except: pass

    # ... (Các hàm encode/decode giữ nguyên) ...
    def encode_text(self, text):
        if not text: return ""
        words = text.split(" ")
        encoded_words = []
        for word in words:
            if not word: 
                encoded_words.append("")
                continue
            if re.match(r'^-?\d+[\.,]\d+$', word):
                clean_num = word.replace(',', '.')
                int_p, frac_p = clean_num.split('.')
                formatted_int = int_p.zfill(2) 
                encoded_words.append(f"[1{formatted_int}{frac_p}]")
            elif re.match(r'^-?\d+$', word):
                num = int(word)
                if num == 0: encoded_words.append("[@]]")
                else:
                    prefix = "~" if num < 0 else ""
                    abs_num = abs(num)
                    parts = ""
                    if abs_num >= 10:
                        parts += f"{(abs_num // 10) - 1 if abs_num >= 20 else (abs_num // 5) - 1}@]"
                        remainder = abs_num % 10
                        if remainder > 0: parts += f"{remainder}@"
                    elif abs_num % 5 == 0:
                        parts += f"{abs_num // 5}@@]"
                    else:
                        parts += f"{abs_num}@,"
                    encoded_words.append(f"[{prefix}{parts}]")
            else:
                chars = ""
                for char in word:
                    u_char = char.upper()
                    if u_char in self.CHAR_DICT: chars += self.CHAR_DICT[u_char]
                    elif char in self.SPECIAL_CHARS: chars += f"((.{char}"
                    else: chars += char
                encoded_words.append(chars)
        return " ".join(encoded_words)

    def decode_text(self, encoded_text):
        words = encoded_text.split(" ")
        decoded_words = []
        for word in words:
            if not word: continue
            if word.startswith("[") and word.endswith("]"):
                core = word[1:-1]
                if core.startswith("1") and core.isdigit() and len(core) >= 4:
                    int_p = str(int(core[1:3]))
                    frac_p = core[3:]
                    decoded_words.append(f"{int_p}.{frac_p}")
                elif any(marker in core for marker in ["@]", "@,", "~"]):
                    is_neg = "~" in core
                    clean = core.replace("~", "")
                    if "@]" in clean:
                        parts = clean.split("@]")
                        val_str = parts[0].replace("@", "") 
                        val = (int(val_str) + 1) * 10 if val_str.isdigit() else 0
                        if len(parts) > 1 and "@" in parts[1]:
                            rem = parts[1].replace("@", "").replace(",", "")
                            val += int(rem) if rem.isdigit() else 0
                        decoded_words.append(str(-val if is_neg else val))
                    else:
                        val = clean.replace("@,", "").replace("@", "")
                        if val.isdigit(): decoded_words.append(str(-int(val) if is_neg else val))
                        else: decoded_words.append(core)
                else: decoded_words.append(core)
            else:
                decoded_words.append(self._decode_chars(word))
        return " ".join(decoded_words)

    def _decode_chars(self, word):
        temp = word
        for code in self.SORTED_DECODE_KEYS:
            if code in temp: temp = temp.replace(code, self.REVERSE_DICT[code])
        for char in self.SPECIAL_CHARS:
            spec = f"((.{char}"
            if spec in temp: temp = temp.replace(spec, char)
        return temp

    def nedt_cli(self, filename):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"{Fore.CYAN}[NED-T CLI MODE] - File: {filename}")
        lines = [""]
        curr_idx = 0
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print(f"{Fore.GREEN}NOVEC-ENCRYPT EDITOR: {filename}")
            for i, l in enumerate(lines):
                p = f"{Fore.CYAN}> " if i == curr_idx else "  "
                print(f"{p}{l}")
            
            char = msvcrt.getch()
            if char == b'\x11': break
            elif char == b'\x1b':
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write("##NVEC_ENC_V1##\n")
                    for l in lines: f.write(self.encode_text(l) + "\n")
                print(f"\n{Fore.GREEN}Đã mã hóa thành công!"); time.sleep(1); break
            elif char == b'\r': lines.insert(curr_idx+1, ""); curr_idx += 1
            elif char == b'\x08':
                if len(lines[curr_idx]) > 0: lines[curr_idx] = lines[curr_idx][:-1]
                elif curr_idx > 0: lines.pop(curr_idx); curr_idx -= 1
            elif char == b'\xe0':
                special = msvcrt.getch()
                if special == b'H' and curr_idx > 0: curr_idx -= 1
                elif special == b'P' and curr_idx < len(lines) - 1: curr_idx += 1
            else:
                try: lines[curr_idx] += char.decode('utf-8')
                except: pass

def mainnvc():
    vm = NovecStudio()
    logo = f"""{Fore.LIGHTBLUE_EX}
          ████████                ████████████████████████████       ██████████████
        ████    ████            ████                         ████            ████
          ████    ████         ████                ████      ████            ████
           ████    ████       ████   ███████████   ████      ████   ██████   ████
            ████    ████     ████                  ████      ████            ████
             ████    ████   ████                   ████      ████            ████
              ████    █████████      ███████████   ████████████              ████

          NED-T CLI (c)Nguyễn Lý Nam Việt. All rights reserved.
    """
    
    # Danh sách các định dạng được coi là Code (Mở bằng IDE)
    CODE_EXTS = ['.py', '.cpp', '.js', '.css', '.html', '.c', '.java', '.h']
    # Danh sách các định dạng văn bản thường (Mở bằng TXT Editor)
    TEXT_EXTS = ['.txt', '.docx', '.log', '.md', '.json']

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        lblueboot_animation(logo, 0.0022)
        print(f"Lệnh: {Fore.YELLOW}new <tên_file>{Fore.WHITE} (support .js, .css, .docx, .cpp...)")
        
        try:
            user_input = input(f"{Fore.CYAN}>>> {Fore.WHITE}").strip()
            if not user_input or user_input.lower() == 'exit': break
            
            if user_input.startswith("new "):
                filename = user_input[4:].strip()
                if not filename: continue
                
                # Tự động thêm .py nếu không có đuôi
                if '.' not in filename:
                    filename += '.py'
                
                # Tạo file nếu chưa có
                if not os.path.exists(filename):
                    with open(filename, 'w', encoding='utf-8') as f: f.write("")
                
                # XỬ LÝ ĐA ĐỊNH DẠNG:
                ext = os.path.splitext(filename)[1].lower()
                
                if ext in CODE_EXTS:
                    vm.python_ide_cli(filename)
                elif ext in TEXT_EXTS:
                    vm.txt_cli(filename)
                else:
                    vm.txt_cli(filename)

            elif user_input.startswith("python "):
                vm.python_ide_cli(user_input[7:].strip())
            
            elif user_input.startswith("nedt "):
                fname = user_input[5:].strip()
                if not fname.endswith(".nvec"): fname += ".nvec"
                vm.nedt_cli(fname)

            elif user_input.startswith("txt "):
                vm.txt_cli(user_input[4:].strip())
            
        except KeyboardInterrupt: break


def novec_paint_app():
    root = tk.Toplevel()
    root.title("Novec Paint Engine - Win95")
    root.geometry("800x600")
    root.configure(bg="#c0c0c0") 
    root.resizable(False, False)

    class PaintMode:
        def __init__(self, master):
            self.master = master
            self.color_fg = 'black'
            self.color_bg = 'white'
            self.old_x = None
            self.old_y = None
            self.pen_width = 2
            
            # Khung chứa toàn bộ ứng dụng để tạo viền 3D
            self.main_border = tk.Frame(self.master, bg="#c0c0c0", bd=2, relief="raised")
            self.main_border.pack(fill="both", expand=True, padx=2, pady=2)
            
            self.drawWidgets()
            
            # Bind sự kiện chuột
            self.c.bind('<B1-Motion>', self.paint) 
            self.c.bind("<ButtonRelease-1>", self.reset)

        def paint(self, e):
            if self.old_x and self.old_y:
                self.c.create_line(self.old_x, self.old_y, e.x, e.y, 
                                   width=self.pen_width, fill=self.color_fg, 
                                   capstyle='round', smooth=True)
            self.old_x = e.x
            self.old_y = e.y

        def reset(self, e):
            self.old_x = None
            self.old_y = None    

        def change_width(self, val):
            self.pen_width = int(float(val))

        def change_fg(self):
            color = colorchooser.askcolor(color=self.color_fg)[1]
            if color: self.color_fg = color
            self.btn_fg.configure(bg=self.color_fg) # Cập nhật màu nút xem trước

        def clear_canvas(self):
            self.c.delete('all')

        def drawWidgets(self):
            # 1. TOOLBAR (Thanh công cụ bên trái)
            self.toolbar = tk.Frame(self.main_border, bg="#c0c0c0", width=50, bd=2, relief="raised")
            self.toolbar.pack(side='left', fill='y', padx=2, pady=2)

            tk.Label(self.toolbar, text="Tools", bg="#000080", fg="white", font=("Arial", 8, "bold")).pack(fill="x")

            # Nút chọn màu (Cải tiến giao diện)
            tk.Label(self.toolbar, text="Color:", bg="#c0c0c0", font=("Arial", 8)).pack(pady=(5,0))
            self.btn_fg = tk.Button(self.toolbar, bg=self.color_fg, width=4, height=1, 
                                    relief="sunken", command=self.change_fg)
            self.btn_fg.pack(pady=5)

            # Thanh trượt độ dày (Sử dụng Scale kiểu Win 95)
            tk.Label(self.toolbar, text="Size", bg="#c0c0c0", font=("Arial", 8)).pack()
            self.slider = tk.Scale(self.toolbar, from_=1, to=20, orient="vertical", 
                                   bg="#c0c0c0", bd=1, relief="flat", highlightthickness=0,
                                   command=self.change_width)
            self.slider.set(self.pen_width)
            self.slider.pack(pady=5)

            # Nút xóa
            self.btn_clear = tk.Button(self.toolbar, text="Clear", font=("Arial", 8),
                                       bg="#c0c0c0", relief="raised", bd=2, 
                                       command=self.clear_canvas)
            self.btn_clear.pack(side="bottom", fill="x", padx=2, pady=5)

            # 2. CANVAS (Khung vẽ nằm trong một Frame viền chìm)
            self.canvas_frame = tk.Frame(self.main_border, bg="#808080", bd=3, relief="sunken")
            self.canvas_frame.pack(side='right', fill='both', expand=True, padx=5, pady=5)

            self.c = tk.Canvas(self.canvas_frame, bg=self.color_bg, cursor="pencil", 
                               highlightthickness=0)
            self.c.pack(fill='both', expand=True)

            # 3. MENU (Chuyên nghiệp hơn)
            menu_bar = tk.Menu(self.master)
            self.master.config(menu=menu_bar)
            
            file_menu = tk.Menu(menu_bar, tearoff=0)
            menu_bar.add_cascade(label="File", menu=file_menu)
            file_menu.add_command(label="Clear All", command=self.clear_canvas)
            file_menu.add_separator()
            file_menu.add_command(label="Exit", command=self.master.destroy)

    PaintMode(root)


def novec_clock_pro():
    root = tk.Toplevel()
    root.title("NOVEC Time Engine")
    root.geometry("450x300")
    root.configure(bg="#E4E2E2")
    root.resizable(False, False)

    # --- STYLE ---
    font_main = ("Consolas", 40, "bold")
    font_sub = ("Consolas", 12)
    bg_color = "#E4E2E2"
    fg_time = "#1F5573"
    fg_text = "#1F5573"

    # --- UI ELEMENTS ---
    lbl_time = tk.Label(root, text="00:00:00", font=font_main, bg=bg_color, fg=fg_time)
    lbl_time.pack(pady=20)

    lbl_info = tk.Label(root, text="SYSTEM TIME (GMT+7)", font=font_sub, bg=bg_color, fg=fg_text)
    lbl_info.pack()

    # Khu vực đếm ngược (Timer)
    timer_frame = tk.Frame(root, bg=bg_color)
    timer_frame.pack(pady=20)

    tk.Label(timer_frame, text="Set Timer (sec):", bg=bg_color, fg=fg_text).pack(side=tk.LEFT)
    entry_sec = tk.Entry(timer_frame, width=10, font=font_sub)
    entry_sec.pack(side=tk.LEFT, padx=10)

    # --- LOGIC ---
    mode = "clock" # Chế độ mặc định

    def update_display():
        if mode == "clock":
            current = time.strftime("%H:%M:%S")
            lbl_time.config(text=current, fg=fg_time)
            lbl_info.config(text=time.strftime("📅 %d/%m/%Y -- GMT+7"))
        root.after(1000, update_display)

    def start_timer():
        nonlocal mode
        try:
            seconds = int(entry_sec.get())
            mode = "timer"
            
            def run_countdown():
                nonlocal mode
                for x in range(seconds, -1, -1):
                    if mode == "clock": break # Thoát nếu người dùng hủy
                    
                    sec = x % 60
                    min = (x // 60) % 60
                    hour = x // 3600
                    
                    lbl_time.config(text=f"{hour:02}:{min:02}:{sec:02}", fg="#1F5573")
                    lbl_info.config(text="⏳ COUNTDOWN ACTIVE")
                    time.sleep(1)
                e
                if mode == "timer":
                    lbl_time.config(text="00:00:00", fg="#FF0000")
                    lbl_info.config(text="🔔 TIME UP!")
                    winsound.Beep(1000, 500)
                    winsound.Beep(1000, 400)
                    mode = "clock" # Tự động quay về đồng hồ sau khi xong

            # Chạy đếm ngược trong luồng riêng để không bị treo giao diện
            threading.Thread(target=run_countdown, daemon=True).start()
        except ValueError[998]:
            lbl_info.config(text="⚠️ Vui lòng nhập số giây!", fg="red")

    btn_start = tk.Button(timer_frame, text="START", command=start_timer, bg="#C0C0C0", fg="white")
    btn_start.pack(side=tk.LEFT)

    update_display()
    root.mainloop()


avev = """
    $t$i+=_Ôooooo3oeo4o3o0@x $c,@z1_, @u$i+=2ooooo3oeo4o3o0 @vee2@v dd*,@zooooo3oeo4o3o0@x $c1.5 $k+=_41. @s!,@z2 @s!+=_Ô $i1.ee5u.$i
    _1,@z or3 ++,@z1++ @v,@z4 ooooo3oeo4o3o0$iur*: 0991, 0992, 0993, 0994, 0995, 0996, 0997, 0998, 0999, 09910, 09911, 09912, 09913, 09914.
    …!1.ooooo3oeo4o3o0 @s!u.1. $k_2ooooo3oeo4o3o0@x $i,@z4@ @x1.ur4 ooooo3oeo4o3o0@xu.@ee*ooooo3oeo4o3o0 @s!,@z2 $c+=1@v ++$r$t$k + ++ 
    dd*ee3 $t$i_,@z1$t ooooo3oeo4o3o0@xu.@ee*ooooo3oeo4o3o0 ooooo3oeo4o3o0$i+=@ZÂooooo3oeo4o3o0 @y+=4ooooo3oeo4o3o0 dd*ee1ooooo3oeo
    4o3o0 $k+=_41. ooooo3oeo4o3o0$iur* ooooo3oeo4o3o0$i+=5@u ++,@z1++ hlt@1 $tur5 $t$r_ooooo3oeo4o3o0@x ++$iu.=_41. ooooo3oeo4o3o0$iur*
    ooooo3oeo4o3o0@x ++=hlt$i+=_Ôooooo3oeo4o3o0@x ++_1 $t$r+=_Ôooooo3oeo4o3o0@x @v,@z4 ooooo3oeo4o3o0@xu.+=_2ooooo3oeo4o3o0 ++$iur*or*ooo
    oo3oeo4o3o0@x $t$r1.2ooooo3oeo4o3o0$i w%nu.@z1 [1@]] $k+=2ooooo3oeo4o3o0 hlt$i1.ee1ooooo3oeo4o3o0 ++$i_ $c+=_5 ooooo3oeo4o3o0$ior1 w%
    nu.,@z1 @x1.or1 $i,@z5ooooo3oeo4o3o0 $t+=_3ooooo3oeo4o3o0@x [49@]] @x1.@x,@z$c@$tyu.ooooo3oeo4o3o0@x $kur*or5ooooo3oeo4o3o0@x $t$re
    e*ooooo3oeo4o3o0 [49@]] @x1.@x,@z$c@$t @yu.ooooo3oeo4o3o0@x $kur*or*ooooo3oeo4o3o0@x. ooooo3oeo4o3o0@xu.@ee*ooooo3oeo4o3o0 ooooo3oeo4
    o3o0$i+=@ZÂooooo3oeo4o3o0 2: @y_ ooooo3oeo4o3o0@xur*or21. @yu.2ooooo3oeo4o3o0@x ++@v@y +=1ooooo3oeo4o3o0 w%nu.@z1 ooooo3oeo4o3o0$i1.ee2u
    ++,@z1++ @u$i1.1@v ooooo3oeo4o3o0$iur* /if1 /if2 /if3 /if4 /if5 /if6 /if7 /if8 /if9 /if0. ooooo3oeo4o3o0@xu.@ee*ooooo3oeo4o3o0 ooooo3o
    eo4o3o0$i+=@ZÂooooo3oeo4o3o0 3: @y_ $c,@z5ooooo3oeo4o3o0 dd*,@z4 $kor4 $t,@z@ hlt1.1++$i $i_,@z5$t ++$iur*or*ooooo3oeo4o3o0@x $t$r1.2ooooo
    3oeo4o3o0$i $c,@z1_ $k+=_41.. $t$i+=_Ôooooo3oeo4o3o0@x $c,@z1_: ++$iur*or*ooooo3oeo4o3o0@x $t$r1.2ooooo3oeo4o3o0$i $k+=_41. [98@]9@] $r
    $r_$r [98@]9@] $i1.ee5ooooo3oeo4o3o0 $t,@z51. dd*,@zooooo3oeo4o3o0@x hlt$i+=_Ôooooo3oeo4o3o0@x $c1.5 $k+=_41. dd*_1 ++$i1.3 $k,@z2 @y_ $c,
          

    @z5ooooo3oeo4o3o0 dd*,@z4 hlt1.1++$i $i_,@z5$t $t1.1ooooo3oeo4o3o0$i ooooo3oeo4o3o0aw*ooooo3oeo4o3o0@x hlt1.ee3@v $t$r,@z $k+=_41. @s!,@z2
    @u$i+=2ooooo3oeo4o3o0 @vee2@v ooooo3oeo4o3o0_@s++~++$k1. @s!26.55.23 dd*,@z4 $i1.ee5ooooo3oeo4o3o0 $kee*ooooo3oeo4o3o0 [1@,] @v,@z2oo
    ooo3oeo4o3o0 $i1.2ooooo3oeo4o3o0$i $t$i+=_Ôooooo3oeo4o3o0@x $c,@z1_ ooooo3oeo4o3o0$iur* $t$iee1 ooooo3oeo4o3o0,@z2@, $c,@z5ooooo3oeo4o3o0 
    $i,@z4@ @ee*ooooo3oeo4o3o0 $t+=@ZÂ@v $t1.ee1@u $tu.5++ $t$r,@z41. ooooo3oeo4o3o0@x$i1.ee5@v @s!,@z2 w%nu.,@z@ $k,@z51. $k,@z51. @x1.,@z_
    @y1.ee5ooooo3oeo4o3o0 ++$k1. $c,@zooooo3oeo4o3o0 dd*+=2u. ooooo3oeo4o3o0$i, ++$iu.++ $c,@z5ooooo3oeo4o3o0 ++_1 [1@,] ooooo3oeo4o3o0@
    @z2@ @vor11. @s!u.@s!,3 _2,.$i27*,$i/if@w$k1.hlt27*,,@z$iooooo3oeo4o3o01.@w@t27*u.u.eo4o3o0,@x$khlt@w4@s!ooooo3oe /i
    f@s!27*u,hlt$r$c@s!++ 1.@@s!,w%n27*$c@s!++u.hlt@w$i
"""
def show_fake_error_999():
    os.system('cls' if os.name == 'nt' else 'clear')
    play_startup_sound("a\\Untitled334.wav")
    ("\033[41m\033[97m" + " " * 80)
    rboot_animation(" [!] CRITICAL SYSTEM ERROR: CODE 999 ".center(80), 0.0001)
    rboot_animation(" " * 80)
    rboot_animation("\n  A fatal exception has occurred at 0x0000999. 0x000000000991 The Novec-core has been halted.", 0.0001)
    rboot_animation("  All unsaved data in the current session may be lost.", 0.0001)
    time.sleep(1)

    whiteboot_animation(avev, 0.0001)
    rboot_animation("  * Check your Python environment and dependencies.", 0.0001)
    rboot_animation("\n" + " " * 80)
    rboot_animation("  PRESS [CTRL + C] TO ATTEMPT SYSTEM RECOVERY AND RETURN TO SHELL  ".center(80), 0.0001)
    
    try:
        # Vòng lặp vô tận để giữ màn hình lỗi
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        # Khi bấm Ctrl+C sẽ thoát hàm này và quay lại Main Shell
        print(Fore.GREEN + "\n\n[SYSTEM] Recovering... Please wait.")
        time.sleep(1.5)
        return


def novec_install_app(url, filename):
    print(Fore.CYAN + f"Connecting to NOVEC GitHub Repository...")
    try:
        response = requests.get(url)
        if response.status_code == 200:
            # Lưu file với mã hóa utf-8 để tránh Error[998] font tiếng Việt
            with open(filename, "w", encoding="utf-8") as f:
                f.write(response.text)
            print(Fore.GREEN + f"✅ Installed {filename} successfully!")
            return True
        else:
            print(Fore.RED + "❌ Failed to reach GitHub Server.")
    except Exception as e:
        print(Fore.RED + f"❌ Connection Error[998]: {e}")







questions = [
    {
        "question": "What is the capital of Vietnam?",
        "options": ["A. Hue", "B. Hanoi", "C. Da Nang", "D. HCM City"],
        "answer": "B"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Venus", "B. Jupiter", "C. Mars", "D. Saturn"],
        "answer": "C"
    },
    {
        "question": "What is the square root of 64?",
        "options": ["A. 6", "B. 7", "C. 8", "D. 9"],
        "answer": "C"
    },
    {
        "question": "What is the 'hello' in French?",
        "options": ["A. Bonjour", "B. bonsoir", "C. bonne nuit", "D. Bunguor"],
        "answer": "A"
    },
    {
        "question": "When was the Python programming language created?",
        "options": ["A. 1999", "B. 1991", "C. 2009", "D. 1987"],
        "answer": "B"
    },
    {
        "question": "Which ward is Landmark 81 located in?",
        "options": ["A. Thạnh Mỹ Tây", "B. Điện Biên Phủ", "C. Bình Thạnh ", "D. Tân Thạnh Mỹ"],
        "answer": " A"
    }
]

def play_millionaire():
    total_prize = 10000
    print(f"\n{Fore.CYAN}=== WHO WANTS TO BE A MILLIONAIRE: SURVIVOR ==={Fore.WHITE}")
    print(f"Starting balance: {Fore.CYAN}${total_prize}{Fore.WHITE}")
    
    for i, q in enumerate(questions):
        if total_prize <= 0:
            break

        print(f"\n--- Question {i+1} ---")
        print(f"Current Balance: {Fore.GREEN}${total_prize}{Fore.WHITE}")
        print(f"Question: {q['question']}")
        for option in q['options']:
            print(option)
            
        user_choice = input("\nYour answer (A/B/C/D): ").strip().upper()
        
        if user_choice == q['answer']:
            total_prize += 10000
            print(f"{Fore.GREEN}CORRECT! +$1000{Fore.WHITE}")
        else:
            total_prize -= 10000
            print(f"{Fore.RED}WRONG! -$1000. The correct answer was {q['answer']}{Fore.WHITE}")
            if total_prize <= 0:
                print(f"\n{Fore.RED}[GAME OVER] You are broke! Balance: $0{Fore.WHITE}")
                return
    print(f"\n{Fore.CYAN}=== QUIZ FINISHED ==={Fore.WHITE}")
    print(f"Final Prize: {Fore.YELLOW}${total_prize}{Fore.WHITE}")
    if total_prize > 1000000:
        print(f"{Fore.MAGENTA}Amazing! You are a true NOVEC Millionaire!{Fore.WHITE}")



def start_countdown(duration_str):
    try:
        # Parse duration (e.g., "10sec", "5min", "1hour")
        duration_str = duration_str.lower().strip()
        
        if duration_str.endswith("sec"):
            seconds = int(duration_str.replace("sec", ""))
        elif duration_str.endswith("min"):
            seconds = int(duration_str.replace("min", "")) * 60
        elif duration_str.endswith("hour"):
            seconds = int(duration_str.replace("hour", "")) * 3600
        else:
            return "Error: Invalid format. Use 10sec, 5min, or 1hour."

        print(f"\n{Fore.YELLOW}[TIMER] Started for {duration_str}. Press Ctrl+C to stop.{Fore.WHITE}")
        
        while seconds >= 0:
            # Format time as HH:MM:SS
            mins, secs = divmod(seconds, 60)
            hours, mins = divmod(mins, 60)
            timer_display = f"{hours:02d}:{mins:02d}:{secs:02d}"
            
            # Print on the same line using \r
            print(f"\r Remaining Time: {Fore.CYAN}{timer_display}{Fore.WHITE}", end="", flush=True)
            
            time.sleep(1)
            seconds -= 1
            
        print(f"\n{Fore.GREEN}[FINISH] Time's up!{Fore.WHITE}")
        play_startup_sound("a\\Untitled333.wav")
        return "Timer completed."

    except KeyboardInterrupt:
        print(f"\n{Fore.RED}[STOPPED] Timer cancelled by user.{Fore.WHITE}")
        return "Timer stopped."
    except Exception as e:
        return f"Error: {e}"


def start_memory_math_game(event=None):
    # Sử dụng Toplevel để tạo cửa sổ con phụ thuộc vào cửa sổ chính
    game_win = tk.Toplevel()
    game_win.title("NOVEC Math Memory - Level 2")
    game_win.configure(bg="#218CC5")
    game_win.resizable(False, False)

    # Đảm bảo cửa sổ này luôn nằm trên cùng khi mở
    game_win.grab_set()

    # Dữ liệu Level 2: Các cặp phép tính có cùng đáp án
    pairs = [
        ("5+3", 8), ("10-2", 8),
        ("4+6", 10), ("15-5", 10),
        ("2+5", 7), ("9-2", 7),
        ("8+4", 12), ("14-2", 12),
        ("1+3", 4), ("6-2", 4),
        ("7+2", 9), ("11-2", 9),
        ("3+3", 6), ("8-2", 6),
        ("9+6", 15), ("20-5", 15)
    ]
    
    # Trộn các phép tính
    cards = pairs.copy()
    random.shuffle(cards)

    buttons = []
    revealed = [] # Lưu index của các ô đang mở
    matched_count = 0

    def check_match():
        nonlocal matched_count
        if len(revealed) != 2:
            return
            
        idx1, idx2 = revealed
        
        # Kiểm tra nếu kết quả bằng nhau
        if cards[idx1][1] == cards[idx2][1]:
            buttons[idx1].config(state="disabled", disabledforeground="red", bg="#dbdbdb")
            buttons[idx2].config(state="disabled", disabledforeground="red", bg="#dbdbdb")
            matched_count += 2
            if matched_count == len(cards):
                messagebox.showinfo("Success", "Good job!")
                game_win.destroy()
        else:
            # Nếu sai, úp lại (xóa text và trả về trạng thái nổi lên)
            buttons[idx1].config(text="", relief="raised")
            buttons[idx2].config(text="", relief="raised")
        
        revealed.clear()

    def on_click(idx):
        # Chỉ cho phép click nếu chưa mở quá 2 ô và ô đó chưa được chọn
        if len(revealed) < 2 and idx not in revealed:
            buttons[idx].config(text=cards[idx][0], relief="sunken")
            revealed.append(idx)
            
            if len(revealed) == 2:
                # Chờ 0.6 giây để người dùng kịp nhìn phép tính rồi mới kiểm tra
                game_win.after(600, check_match)
    grid_frame = tk.Frame(game_win, bg="#808080", bd=2, relief="sunken")
    grid_frame.pack(padx=20, pady=20)

    for i in range(16):
        btn = tk.Button(grid_frame, text="", width=6, height=2,
                       bg="#c0c0c0", font=("Tahoma", 10, "bold"),
                       relief="raised", borderwidth=3,
                       command=lambda i=i: on_click(i))
        r, c = divmod(i, 4)
        btn.grid(row=r, column=c, padx=3, pady=3)
        buttons.append(btn)

    # Trạng thái hướng dẫn phía dưới
    tk.Label(game_win, text="Level 2: Match Equal Results", bg="#c0c0c0", 
             font=("Tahoma", 8), relief="groove", bd=1).pack(pady=5, fill="x")

def start_memory_game(event=None):
    # Tạo cửa sổ con (Toplevel) thay vì cửa sổ chính mới
    game_win = tk.Toplevel()
    game_win.title("NOVEC Memory Match v1.0")
    game_win.configure(bg="#218CC5")
    game_win.resizable(False, False)

    # Đảm bảo người dùng tập trung vào cửa sổ game
    game_win.grab_set()

    # Dữ liệu Level 1: Các cặp icon
    icons = ['🚀', '🚀', '🎨', '🎨', '🎮', '🎮', '⭐', '⭐', 
             '💾', '💾', '🎵', '🎵', '🔋', '🔋', '💻', '💻']
    random.shuffle(icons)

    buttons = []
    revealed = [] # Lưu vị trí các ô đang mở
    matched_count = 0

    def check_match():
        nonlocal matched_count
        # Kiểm tra an toàn để tránh lỗi click quá nhanh
        if len(revealed) != 2:
            return

        idx1, idx2 = revealed
        if icons[idx1] == icons[idx2]:
            # Nếu khớp: Đổi màu xanh (Blue) như code cũ của Việt và khóa nút
            buttons[idx1].config(state="disabled", disabledforeground="blue", bg="#dbdbdb")
            buttons[idx2].config(state="disabled", disabledforeground="blue", bg="#dbdbdb")
            matched_count += 2
            if matched_count == len(icons):
                messagebox.showinfo("Success", "WOW. you are complete")
                game_win.destroy()
        else:
            # Nếu không khớp: Úp lại (xóa icon và trả về trạng thái nổi lên)
            buttons[idx1].config(text="", relief="raised")
            buttons[idx2].config(text="", relief="raised")
        
        revealed.clear()

    def on_click(idx):
        # Chỉ xử lý khi chưa mở đủ 2 ô và ô này chưa bị mở trước đó
        if len(revealed) < 2 and idx not in revealed:
            # Hiển thị icon và đổi sang trạng thái lún xuống
            buttons[idx].config(text=icons[idx], relief="sunken")
            revealed.append(idx)
            
            if len(revealed) == 2:
                # Đợi 500ms để người chơi kịp nhìn hình thứ 2
                game_win.after(500, check_match)

    # Tạo lưới nút bấm 4x4 theo phong cách Win 95
    grid_frame = tk.Frame(game_win, bg="#9D9D9D", bd=2, relief="sunken")
    grid_frame.pack(padx=20, pady=20)

    for i in range(16):
        btn = tk.Button(grid_frame, text="", width=4, height=2,
                       bg="#c0c0c0", font=("Tahoma", 14, "bold"),
                       relief="raised", borderwidth=3,
                       command=lambda i=i: on_click(i))
        r, c = divmod(i, 4)
        btn.grid(row=r, column=c, padx=2, pady=2)
        buttons.append(btn)

    # Hướng dẫn nhỏ phía dưới
    tk.Label(game_win, text="Find 8 pairs of icons", bg="#c0c0c0", 
             font=("Tahoma", 8), fg="black", relief="groove", bd=1).pack(pady=5, fill="x")

def start_game():
    # Khởi tạo cửa sổ game
    root = tk.Toplevel() # Dùng Toplevel để không làm tắt NOVEC khi đóng game
    root.title("NOVEC: Survival Chase")
    root.resizable(False, False)
    
    W, H = 500, 500
    canvas = tk.Canvas(root, width=W, height=H, bg="#c8c8c8", highlightthickness=0)
    canvas.pack()

    # --- BIẾN TRẠNG THÁI ---
    game_data = {
        "health": 3,
        "score": 0,
        "running": True
    }

    # --- TẠO ĐỐI TƯỢNG ---
    # Người chơi (Xanh lá)
    player = canvas.create_oval(240, 240, 260, 260, fill="#00FF00", outline="#ffffff")
    # Kẻ địch (Đỏ)
    enemy = canvas.create_rectangle(20, 20, 50, 50, fill="#FF0000", outline="#ffffff")
    # Đồ ăn (Vàng)
    food = canvas.create_oval(-20, -20, -20, -20, fill="#FFD700")

    # Văn bản hiển thị chỉ số
    ui_text = canvas.create_text(10, 10, anchor="nw", text="", fill="white", font=("Consolas", 12, "bold"))

    def update_ui():
        canvas.itemconfig(ui_text, text=f"HP: {'❤️' * game_data['health']} | SCORE: {game_data['score']}")

    # --- LOGIC DI CHUYỂN & VA CHẠM ---
    def move_player(event):
        if game_data["running"]:
            x, y = event.x, event.y
            # Giữ người chơi trong màn hình
            x = max(10, min(W-10, x))
            y = max(10, min(H-10, y))
            canvas.coords(player, x-10, y-10, x+10, y+10)

    canvas.bind("<Motion>", move_player)

    def check_collision(obj1, obj2):
        p1 = canvas.coords(obj1)
        p2 = canvas.coords(obj2)
        try:
            return not (p1[2] < p2[0] or p1[0] > p2[2] or p1[3] < p2[1] or p1[1] > p2[3])
        except IndexError[998]: return False

    # --- HỆ THỐNG MÁU & THỜI GIAN ---
    def health_timer():
        if game_data["running"]:
            game_data["health"] -= 1
            update_ui()
            if game_data["health"] <= 0:
                end_game()
            else:
                root.after(5000, health_timer) # 5 giây mất 1 máu

    def spawn_food():
        if game_data["running"]:
            fx = random.randint(20, W-20)
            fy = random.randint(20, H-20)
            canvas.coords(food, fx-8, fy-8, fx+8, fy+8)
            # Nếu không ăn, đồ ăn tự đổi chỗ sau 4 giây
            root.after(4000, spawn_food)

    # --- VÒNG LẶP CHÍNH (GAME LOOP) ---
    def game_loop():
        if game_data["running"]:
            # 1. Kẻ địch đuổi theo
            p_pos = canvas.coords(player)
            e_pos = canvas.coords(enemy)
            
            dx = 2.5 if p_pos[0] > e_pos[0] else -2.5
            dy = 2.5 if p_pos[1] > e_pos[1] else -2.5
            canvas.move(enemy, dx, dy)

            # 2. Kiểm tra va chạm kẻ địch
            if check_collision(player, enemy):
                game_data["health"] -= 1
                update_ui()
                # Đẩy kẻ địch ra xa khi va chạm
                canvas.coords(enemy, 20, 20, 50, 50)
                if game_data["health"] <= 0: end_game()

            # 3. Kiểm tra ăn đồ ăn
            if check_collision(player, food):
                game_data["score"] += 10
                if game_data["health"] < 3: 
                    game_data["health"] += 1
                canvas.coords(food, -20, -20, -20, -20) # Ẩn tạm thời
                update_ui()

            root.after(30, game_loop)

    def end_game():
        game_data["running"] = False
        canvas.create_rectangle(0, 0, W, H, fill="black", stipple="gray50")
        canvas.create_text(W/2, H/2, text="GAME OVER", fill="#FF0000", font=("Consolas", 40, "bold"))
        canvas.create_text(W/2, H/2 + 50, text=f"FINAL SCORE: {game_data['score']}", fill="white", font=("Consolas", 15))

    # Kích hoạt game
    update_ui()
    health_timer()
    spawn_food()
    game_loop()
    
    # Đảm bảo cửa sổ luôn nổi lên trên
    root.attributes('-topmost', True)
    root.mainloop()

# Cho phép chạy thử độc lập file này
    if __name__ == "__main__":
    # Khởi chạy thanh trạng thái ở luồng riêng
        status_thread = threading.Thread(target=novec_status_bar, daemon=True)
        status_thread.start()
        











def open_text_editor():
    root = tk.Tk()
    root.title("NOVEC NED-T")
    root.geometry("800x550")
    novec_bg = "#475359"
    novec_blue = "#3A9BDC"
    draw_mode = False
    pen_color = "red"
    draw_state = {"active": False, "last_x": None, "last_y": None, "color": "red"}

    root.configure(bg=novec_bg)
    pywinstyles.apply_style(root, "dark")
    pywinstyles.change_header_color(root, "#3A9BDC")

    # Tạo các biến Tkinter cần thiết cho Toolbar và Text
    font_family = tk.StringVar(value="Consolas")
    font_size = tk.IntVar(value=15)
    
    # Tạo Scrollbar trước để gắn vào Text Area
    scroll_bar = tk.Scrollbar(root)
    scroll_bar.pack(side="right", fill="y")

    # 2. ĐỊNH NGHĨA TẤT CẢ CÁC HÀM (Logic xử lý)
    def change_font(event=None):
        family = font_family.get()
        size = font_size.get()
        text_area.configure(font=(family, size))

    def save_file():
        try:
            path = filedialog.asksaveasfilename(defaultextension=".txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
            if path:
                data = text_area.get(1.0, tk.END)
                with open(path, "w", encoding="utf-8") as f:
                    f.write(data)
                root.title(f"NOVEC Editor - {os.path.basename(path)}")
        except Exception as e: print(f"Save error: {e}")

    def delete_all_text():
        text_area.delete(1.0, tk.END)
        update_status()

    def update_status(event=None):
        cursor_pos = text_area.index(tk.INSERT)
        line, char = cursor_pos.split('.')
        content = text_area.get(1.0, tk.END)
        total_chars = len(content) - 1
        status_label.config(text=f" Lines: {line} | Column: {char} | Total Chars: {total_chars} ")

    def toggle_draw():
        nonlocal draw_mode
        draw_mode = not draw_mode
        if draw_mode:
            overlay_canvas.place(x=0, y=0, relwidth=1, relheight=1)
            btn_draw.config(bg="#2A97B8", fg="white", text=" Drawing... ")
        else:
            overlay_canvas.place_forget()
            btn_draw.config(bg="#f0f0f0", fg="black", text=" Draw Mode ")

    def start_paint(event):
        draw_state["last_x"], draw_state["last_y"] = event.x, event.y


    def show_about():
        about_window = tk.Toplevel(root)
        about_window.title("About NOVEC NED-T")
        about_window.geometry("350x250")
        about_window.configure(bg="#f0f0f0")

        # --- DÒNG QUAN TRỌNG NHẤT ---
        # (False, False) nghĩa là không cho phép đổi chiều rộng và không cho phép đổi chiều cao
        about_window.resizable(False, False) 

        about_window.attributes("-topmost", True)

        tk.Label(about_window, text="NOVEC NED-T", font=("Arial", 16, "bold"), 
                 bg="#f0f0f0", fg=novec_blue).pack(pady=10)

        about_text = (
        "Version: 1.8\n"
        "Developer: Nguyễn Lý Nam Việt\n"
        "Project: NOVEC OS Ecosystem\n\n"
        "© 2026 NOVEC Studio. All rights reserved.\n"
        "This software is provided for educational\n"
        "purposes and personal use."
        )

        tk.Label(about_window, text=about_text, font=("Arial", 10), 
                 bg="#f0f0f0", justify="center").pack(pady=5)

        tk.Button(about_window, text="Close", width=10, 
                  command=about_window.destroy, bg="#dddddd").pack(pady=15)    
    def align_right():
        try:
        # Kiểm tra xem có vùng chọn (bôi đen) không, nếu không thì lấy dòng hiện tại
            if text_area.tag_ranges("sel"):
               start, end = "sel.first", "sel.last"
            else:
                start, end = "insert linestart", "insert lineend"

            # Xóa các tag căn lề cũ để tránh bị đè lên nhau
            for tag in ["left", "center", "right"]:
                text_area.tag_remove(tag, start, end)

            # Cấu hình tag 'right' với thuộc tính justify="right"
            text_area.tag_configure("right", justify="right")
            text_area.tag_add("right", start, end)
        except Exception as e:
            print(f"Lỗi căn lề phải: {e}")
    def paint_direct(event):
        if draw_state["last_x"] is not None and draw_state["last_y"] is not None:
            overlay_canvas.create_line(
                draw_state["last_x"], draw_state["last_y"], event.x, event.y, 
                fill=draw_state["color"], width=3, capstyle=tk.ROUND, smooth=True
            )
        draw_state["last_x"], draw_state["last_y"] = event.x, event.y

    def stop_paint(event):
        draw_state["last_x"], draw_state["last_y"] = None, None

    def pick_pen_color():
        color = colorchooser.askcolor(title="Chọn màu bút vẽ")[1]
        if color: draw_state["color"] = color

    def make_bold():
        try:
            if not text_area.tag_ranges("sel"): return
            current_font = font.Font(font=text_area.cget("font"))
            bold_font = font.Font(family=current_font.actual("family"), 
                                 size=current_font.actual("size"), weight="bold")
            text_area.tag_configure("bold_style", font=bold_font)
            current_tags = text_area.tag_names("sel.first")
            if "bold_style" in current_tags: text_area.tag_remove("bold_style", "sel.first", "sel.last")
            else: text_area.tag_add("bold_style", "sel.first", "sel.last")
        except: pass
    def align_left():
        try:
            if text_area.tag_ranges("sel"):
                start, end = "sel.first", "sel.last"
            else:
                start, end = "insert linestart", "insert lineend"
            text_area.tag_remove("center", start, end)
            text_area.tag_remove("right", start, end)
            text_area.tag_configure("left", justify="left")
            text_area.tag_add("left", start, end)

        except Exception as e:
            print(f"Lỗi căn lề trái: {e}")
    def align_text(alignment):
        try:
            start, end = ("sel.first", "sel.last") if text_area.tag_ranges("sel") else ("insert linestart", "insert lineend")
            for tag in ["left", "center", "right"]: text_area.tag_remove(tag, start, end)
            text_area.tag_configure(alignment, justify=alignment)
            text_area.tag_add(alignment, start, end)
        except: pass

    def insert_image():
        try:
            path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg *.gif")])
            if path:
                img = tk.PhotoImage(file=path)
                lbl = tk.Label(text_area, image=img, bg=novec_bg)
                lbl.image = img 
                text_area.window_create(tk.INSERT, window=lbl)
        except Exception as e: print(e)

    # 3. TẠO GIAO DIỆN CHÍNH (Xây nhà)
    toolbar = tk.Frame(root, bg=novec_blue, pady=5)
    toolbar.pack(side="top", fill="x")

    # Font Tool
    tk.Label(toolbar, text=" Font: ", bg=novec_blue, fg="white").pack(side="left")
    font_dropdown = ttk.Combobox(toolbar, textvariable=font_family, values=list(font.families()), width=20)
    font_dropdown.pack(side="left", padx=5)
    font_dropdown.bind("<<ComboboxSelected>>", change_font)

    # Size Tool
    tk.Label(toolbar, text=" Size: ", bg=novec_blue, fg="white").pack(side="left")
    size_dropdown = ttk.Combobox(toolbar, textvariable=font_size, values=[10,12,14,16,20,24,32], width=5)
    size_dropdown.pack(side="left", padx=5)
    size_dropdown.bind("<<ComboboxSelected>>", change_font)

    # Text Area
    text_area = tk.Text(root, font=(font_family.get(), font_size.get()), 
                        undo=True, bg=novec_bg, fg="white", insertbackground="white",
                        yscrollcommand=scroll_bar.set, padx=10, pady=10, borderwidth=0)
    text_area.pack(fill="both", expand=True)
    scroll_bar.config(command=text_area.yview)
    text_area.bind("<KeyRelease>", update_status)

    # Canvas Overlay
    overlay_canvas = tk.Canvas(text_area, bg=novec_bg, highlightthickness=0, cursor="pencil")
    overlay_canvas.bind("<Button-1>", start_paint)
    overlay_canvas.bind("<B1-Motion>", paint_direct)
    overlay_canvas.bind("<ButtonRelease-1>", stop_paint)

    # 4. THANH CÔNG CỤ & MENU (Gắn nút bấm)
    btn_draw = tk.Button(toolbar, text=" ✎ Draw Mode ", command=toggle_draw)
    btn_draw.pack(side="left", padx=2)
    
    tk.Button(toolbar, text=" Pen Color ", command=pick_pen_color).pack(side="left", padx=2)
    tk.Button(toolbar, text=" B ", font=("Arial", 10, "bold"), command=make_bold).pack(side="left", padx=2)
    tk.Button(toolbar, text=" Images ", command=insert_image).pack(side="left", padx=2)
    tk.Button(toolbar, text=" ≡> ", command=lambda: align_text("left")).pack(side="left", padx=2)
    tk.Button(toolbar, text=" ≡<> ", command=lambda: align_text("center")).pack(side="left", padx=2)
    btn_left = tk.Button(toolbar, text=" ≡> ", command=align_right)
    btn_left.pack(side="left", padx=2)
    status_bar = tk.Frame(root, bg="#eeeeee")
    status_bar.pack(side="bottom", fill="x")
    status_label = tk.Label(status_bar, text=" Lines: 1 | Column: 0 | Total Chars: 0 ", bg="#eeeeee")
    status_label.pack(side="right", padx=10)

    # Menu
    menu_bar = tk.Menu(root)
    file_menu = tk.Menu(menu_bar, tearoff=0)
    file_menu.add_command(label="Save", command=save_file)
    file_menu.add_command(label="Exit", command=root.destroy)
    menu_bar.add_cascade(label="File", menu=file_menu)
    root.config(menu=menu_bar)
    # Tìm đến đoạn tạo menu_bar và thêm dòng này vào
    help_menu = tk.Menu(menu_bar, tearoff=0)
    help_menu.add_command(label="About NOVEC", command=show_about)
    menu_bar.add_cascade(label="Help", menu=help_menu)
    root.mainloop()


def m_highlighter(text):
    """
    Hàm phân tích cú pháp: 
    Tìm các từ bắt đầu bằng 'm' hoặc 'M' để đổi sang màu Blue.
    """
    words = text.split(' ')
    highlighted_words = []
    
    for word in words:
        if word.lower().startswith('m'):
            # Nếu bắt đầu bằng 'm', đổi sang màu Blue
            highlighted_words.append(f"{Fore.BLUE}{word}{Style.RESET_ALL}")
        else:
            # Các chữ khác giữ màu trắng mặc định
            highlighted_words.append(f"{Fore.WHITE}{word}")
            
    # Nối lại các từ bằng khoảng trắng
    return ' '.join(highlighted_words)

def get_live_highlight_input(prompt):
    """
    Hàm nhập liệu có Live Preview:
    Chỉ nhuộm xanh các từ bắt đầu bằng chữ 'm'.
    """
    sys.stdout.write(prompt)
    sys.stdout.flush()
    
    current_text = ""
    
    while True:
        if msvcrt.kbhit():
            char = msvcrt.getch()
            
            # 1. Nhấn Enter
            if char == b'\r':
                sys.stdout.write('\n')
                return current_text
            
            # 2. Nhấn Backspace (Xóa ký tự)
            elif char == b'\x08':
                if len(current_text) > 0:
                    # Xóa toàn bộ dòng hiển thị cũ
                    sys.stdout.write('\r' + ' ' * (len(prompt) + len(current_text) + 5) + '\r')
                    sys.stdout.write(prompt)
                    current_text = current_text[:-1]
            
            # 3. Gõ ký tự bình thường
            else:
                try:
                    decoded_char = char.decode('utf-8')
                    current_text += decoded_char
                except:
                    continue

            # Xóa dòng để vẽ lại (dùng \r để về đầu dòng)
            sys.stdout.write('\r' + ' ' * (len(prompt) + len(current_text) + 5) + '\r')
            sys.stdout.write(prompt)
            
            # Gọi hàm nhuộm màu riêng cho chữ 'm'
            colored_text = m_highlighter(current_text)
            
            sys.stdout.write(colored_text)
            sys.stdout.flush()

            
                
def dubao():
    
    # --- PHẦN 1: HUẤN LUYỆN BỘ NÃO AI ---
    # Dữ liệu mẫu: [Giờ trong ngày, Độ ẩm %]
    X_train = np.array([[6, 90], [9, 80], [12, 60], [15, 45], [18, 70], [21, 85], [23, 95]])
    # Kết quả tương ứng: [Nhiệt độ °C]
    y_train = np.array([22, 26, 31, 34, 28, 24, 22])
    
    model = LinearRegression()
    model.fit(X_train, y_train)

    # --- PHẦN 2: GIAO DIỆN ĐIỀU KHIỂN ---
    print(Fore.BLUE + Style.BRIGHT + "\n" + "="*45)
    print(Fore.WHITE + Style.BRIGHT + "   HỆ THỐNG XEM & DỰ BÁO THỜI TIẾT AI")
    print(Fore.BLUE + Style.BRIGHT + "="*45)

    while True:
        now_dt = datetime.datetime.now()
        curr_h = now_dt.hour
        curr_m = now_dt.minute

        print(f"\n{Fore.YELLOW}🔔 THÔNG TIN HỆ THỐNG:")
        print(f"🕒 Thời gian hiện tại: {curr_h:02d}:{curr_m:02d}")
        
        print(f"\n{Fore.CYAN}1. Xem nhiệt độ hiện tại (AI phân tích)")
        print(f"{Fore.CYAN}2. Dự báo nhiệt độ theo giờ tùy chỉnh")
        print(f"{Fore.RED}3. Thoát module AI (Quay lại NOVEC)")
        
        choice = input(f"\n{Fore.WHITE}👉 NOVEC/AI > ").strip()

        if choice == '1':
            # AI ước tính dựa trên giờ thực tế, giả định độ ẩm 70%
            current_pred = model.predict([[curr_h, 70]])[0]
            print(f"\n{Fore.GREEN}--- KẾT QUẢ PHÂN TÍCH ---")
            print(f"🌡️ Nhiệt độ ước tính: {Fore.YELLOW}{current_pred:.1f}°C")
            print(f"💧 Độ ẩm môi trường: {Fore.WHITE}70% (Giả định)")

        elif choice == '2':
            try:
                h = float(input(f"{Fore.WHITE}Nhập giờ muốn xem (0-24): "))
                hum = float(input(f"{Fore.WHITE}Nhập độ ẩm dự kiến (%): "))
                res = model.predict([[h, hum]])[0]
                print(f"\n{Fore.MAGENTA}🔮 AI Dự báo: {Fore.YELLOW}{res:.1f}°C")
            except ValueError[998]:
                print(Fore.RED + "❌ Error[998]: Bạn phải nhập số!")

        elif choice in ['3', 'exit', 'thoát']:
            print(Fore.YELLOW + "🔄 Đang quay lại trình thông dịch NOVEC...")
            break # Thoát vòng lặp AI, trả quyền điều khiển cho NOVEC
        
        print(Fore.BLUE + "-"*45)
        time.sleep(0.5)

env = {}

def safe_eval(expr):
    """Hàm xử lý toán học và logic an toàn, gộp từ các phiên bản cũ"""
    global env
    allowed = {
        "__builtins__": None,
        "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos,
        "tan": math.tan, "pi": math.pi, "e": math.e,
        "abs": abs, "round": round, "random": random.random
    }
    
    try:
        # Nếu là lệnh gán biến (VD: x = 10)
        if "=" in expr and "==" not in expr:
            var_name, var_val = expr.split("=")
            var_name = var_name.strip()
            env[var_name] = eval(var_val.strip(), allowed, env)
            return f"Đã gán {var_name} = {env[var_name]}"
        
        # Nếu là lệnh tính toán
        return eval(expr, allowed, env)
    except Exception as e:
        return f"[Bad command of ]: {e}"
def open_paint():
    win = tk.Toplevel()
    win.title("Paint")

    canvas = tk.Canvas(win, bg="white")
    canvas.pack(fill="both", expand=True)
# =========================
# MAIN LOOP
# =========================

novec_history = []

def show_history():
    print(Fore.CYAN + "\n=== NOVEC COMMAND HISTORY ===")
    if not novec_history:
        print(Fore.RED + " (Trống)")
    else:
        for i, cmd in enumerate(novec_history, 1):
            # In số thứ tự màu vàng và lệnh màu trắng
            print(f"{Fore.YELLOW}{i:3} {Fore.WHITE}{cmd}")
    print()

    def save_file(self):
        if self.file_path:
            try:
                # Lấy nội dung từ TextArea
                content = self.query_one("#editor_core").text
                
                # Thực hiện lưu thật vào ổ cứng
                with open(self.file_path, "w", encoding="utf-8") as f:
                    f.write(content)
                
                # Hiện thông báo nổi (Pop-up) trên giao diện Textual
                self.notify(
                    f"SAVED SUCCESSFULLY: {os.path.basename(self.file_path)}",
                    title="NOVEC OS",
                    severity="information",
                    timeout=3 # Thông báo hiện trong 3 giây
                )
                
                # In ra console để Việt kiểm tra ở cửa sổ CMD phía sau
                print(f"\n[SYSTEM]: Data saved to {self.file_path}")
                
            except Exception as e:
                self.notify(f"SAVE FAILED: {e}", severity="Error[998]")
        else:
            self.notify("Error[998]: No file path!", severity="Error[367]")




HEADER = '\033[95m'
OKBLUE = '\033[94m'
ENDC = '\033[0m'
BOLD = '\033[1m'





PIXEL_FONT_6x4 = {
    '0': [
        " █████ ",
        " █   █ ",
        " █   █ ",
        " █   █ ",
        " █   █ ",
        " █████ "
    ],
    '1': [
        "    ▐█ ",
        "    ▐█ ",
        "    ▐█ ",
        "    ▐█ ",
        "    ▐█ ",
        "    ▐█ "
    ],
    '2': [
        " ████  ",
        "     █ ",
        "    ██ ",
        "  ██   ",
        " █     ",
        " █████ "
    ],
    '3': [
        " █████ ",
        "    ▐█ ",
        " █████ ",
        "    ▐█ ",
        "    ▐█",
        " █████ "
    ],
    '4': [
        "   ███ ",
        "  █  █ ",
        " █   █",
        " █████ ",
        "     █ ",
        "     █ "
    ],
    '5': [
        " █████ ",
        " █     ",
        " █████ ",
        "     █ ",
        "     █ ",
        " █████ "
    ],
    '6': [
        " █████ ",
        " █     ",
        " █████ ",
        " █   █ ",
        " █   █ ",
        " █████ "
    ],
    '7': [
        " █████ ",
        "    ▐█ ",
        "    ▐█ ",
        "    ▐█ ",
        "    ▐█ ",
        "    ▐█ "
    ],
    '8': [
        " █████ ",
        " █   █ ",
        " █████ ",
        " █   █ ",
        " █   █ ",
        " █████ "
    ],
    '9': [
        " █████ ",
        " █  ▐█",
        " █████ ",
        "    ▐█ ",
        "    ▐█ ",
        "    ▐█ "
    ],
    ':': [
        "      ",
        "  ▄▄  ",
        "  ▀▀  ",
        "  ▄▄  ",
        "  ▀▀  ",
        "      "
    ],
    ' ': [
        "      ",
        "      ",
        "      ",
        "      ",
        "      ",
        "      "
    ]
}

def render_pixel_6x4(text):
    """Render chuỗi ký tự sang dạng Pixel 6x4 tròn trịa"""
    lines = ["", "", "", "", "", ""]
    for char in text:
        pattern = PIXEL_FONT_6x4.get(char, PIXEL_FONT_6x4[' '])
        for i in range(6):
            lines[i] += pattern[i] + " "
    return "\n".join(lines)

def clean_input_time(val_str):
    """Chuyển đổi dấu phẩy thành dấu chấm để xử lý số thực"""
    try:
        # Thay thế ',' bằng '.' để float() hiểu được
        val_str = val_str.replace(',', '.')
        return float(val_str)
    except ValueError:
        return None

def dem_nguoc(total_seconds):
    os.system('cls' if os.name == 'nt' else 'clear')
    try:
        # Ép kiểu về int để đếm từng giây
        seconds = int(total_seconds)
        while seconds >= 0:
            h, rem = divmod(seconds, 3600)
            m, s = divmod(rem, 60)
            
            # Nếu có giờ thì hiện H:M:S, không thì M:S
            if h > 0:
                time_str = f"{h:02d}:{m:02d}:{s:02d}"
            else:
                time_str = f"{m:02d}:{s:02d}"
            
            pixel_art = render_pixel_6x4(time_str)
            
            # Di chuyển con trỏ về đầu (không nháy màn hình)
            sys.stdout.write("\033[H")
            print("\n")
            
            # Màu sắc dựa trên thời gian còn lại
            color = Fore.GREEN if seconds > 10 else Fore.RED
            sys.stdout.write(color + pixel_art + Style.RESET_ALL)
            
            sys.stdout.write(f"\n\n[Press: Ctrl + C] | To STOP: {time_str}")
            sys.stdout.flush()
            
            time.sleep(1)
            seconds -= 1
    
        winsound.Beep(1000, 900)
        time.sleep(2)
        
    except KeyboardInterrupt:
        print(f"\n\n{Fore.MAGENTA}[!] Đã dừng bộ đếm.")
        time.sleep(1)

def menu_timer():
    """Hàm giao diện chọn đơn vị đếm giờ"""
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + "╔════════════════════════════════════╗")
        print(Fore.CYAN + "║       NOVEC SMART TIMER v4.0       ║")
        print(Fore.CYAN + "╚════════════════════════════════════╝")
        print(Fore.WHITE + " What is unit you want to count?:")
        print(" [1] Đếm theo GIÂY (Seconds)")
        print(" [2] Đếm theo PHÚT (Minutes)")
        print(" [3] Đếm theo GIỜ  (Hours)")
        print(" [0] Thoát")
        
        choice = input(Fore.YELLOW + "\n YOUR CHOOSE > " + Style.RESET_ALL).strip()
        
        if choice == '0': break
        if choice not in ['1', '2', '3']: continue
        
        val_input = input(Fore.WHITE + " Enter the time (e.g., 1.5 or 2.5): ").strip()
        num = clean_input_time(val_input)
        
        if num is None or num < 0:
            print(Fore.RED + "[!] ERROR: Please enter a valid positive number..")
            time.sleep(1.5)
            continue
            
        # Quy đổi ra giây
        seconds_to_run = 0
        if choice == '1': seconds_to_run = num
        elif choice == '2': seconds_to_run = num * 60
        elif choice == '3': seconds_to_run = num * 3600
        
        dem_nguoc(seconds_to_run)





def clear_screen():
    # Xóa màn hình terminal để trông giống một ứng dụng riêng biệt
    os.system('cls' if os.name == 'nt' else 'clear')

def draw_interface(filename, lines_count):
    print(Fore.BLUE + """
          
        
              ██              ███████████████
      ██      ██    █████     ██ 
    ██  ██    ██  ██    ██    ██    ████████      ████ █   █
  ██      ██  ██  ██    ██    ██                  ██   █   █
██          ████    ████      ██    ████████      ████ ███ █   
""")
    print(f"{OKBLUE}╔" + "═" * 58 + "╗")
    print(f"║ {BOLD}NOVEC TEXT EDITOR v1.0{ENDC}{OKBLUE} ".ljust(68) + "║")
    print(f"║ File: {filename.ljust(50)} ║")
    print(f"╠" + "═" * 58 + "╣")
    print(f"║ {ENDC}Hướng dẫn: Nhập nội dung. Gõ {BOLD}:wq{ENDC} để Lưu & Thoát.         {OKBLUE}║")
    print(f"╚" + "═" * 58 + "╝" + f"{ENDC}\n")

SUPPORTED_LANGS = {
    "1": ("fr", "French"), "2": ("en", "English"), "3": ("de", "German"),
    "4": ("it", "Italian"), "5": ("es", "Spanish"), "6": ("ru", "Russian"),
    "7": ("pt", "Portuguese"), "8": ("nl", "Dutch"), "9": ("pl", "Polish"),
    "10": ("sv", "Swedish"), "11": ("vi", "Vietnamese"), "12": ("ja", "Japanese"),
    "13": ("ko", "Korean"), "14": ("zh-CN", "Chinese"), "15": ("th", "Thai"),
    "16": ("hi", "Hindi"), "17": ("id", "Indonesian"), "18": ("lo", "Lao"),
    "19": ("km", "Khmer"), "20": ("ms", "Malay"),
    "21": ("ar", "Arabic"), "22": ("tr", "Turkish"), "23": ("he", "Hebrew"),
    "24": ("el", "Greek"), "25": ("cs", "Czech"), "26": ("da", "Danish"),
    "27": ("fi", "Finnish"), "28": ("no", "Norwegian"), "29": ("hu", "Hungarian"),
    "30": ("uk", "Ukrainian"), "31": ("bg", "Bulgarian"), "32": ("hr", "Croatian"),
    "33": ("ro", "Romanian"), "34": ("sk", "Slovak"), "35": ("sl", "Slovenian"),
    "36": ("et", "Estonian"), "37": ("lv", "Latvian"), "38": ("lt", "Lithuanian"),
    "39": ("is", "Icelandic"), "40": ("ga", "Irish"),
    "41": ("fa", "Persian"), "42": ("ur", "Urdu"), "43": ("bn", "Bengali"),
    "44": ("pa", "Punjabi"), "45": ("ta", "Tamil"), "46": ("te", "Telugu"),
    "47": ("kn", "Kannada"), "48": ("ml", "Malayalam"), "49": ("my", "Burmese"),
    "50": ("tl", "Tagalog"), "51": ("af", "Afrikaans"), "52": ("sw", "Swahili"),
    "53": ("yo", "Yoruba"), "54": ("zu", "Zulu"), "55": ("am", "Amharic"),
    "56": ("sq", "Albanian"), "57": ("hy", "Armenian"), "58": ("az", "Azerbaijani"),
    "59": ("eu", "Basque"), "60": ("be", "Belarusian"),
    "61": ("la", "Latin"), "62": ("eo", "Esperanto"), "63": ("mn", "Mongolian"),
    "64": ("ka", "Georgian"), "65": ("gl", "Galician"), "66": ("gu", "Gujarati"),
    "67": ("ky", "Kyrgyz"), "68": ("mk", "Macedonian"), "69": ("ne", "Nepali"),
    "70": ("sr", "Serbian")
}

def display_help():
    """Display the 70-language code table in a 4-column layout"""
    print(f"╔═══════════════════════════════════════════════════════════════════════════════════════╗")
    print(f"║                      NOVEC TRANSLATOR PRO - 70 LANGUAGES UPDATE                       ║")
    print(f"╚═══════════════════════════════════════════════════════════════════════════════════════╝")
    
    items = list(SUPPORTED_LANGS.items())
    total = len(items)
    cols = 4
    rows = (total + cols - 1) // cols
    
    for r in range(rows):
        line = ""
        for c in range(cols):
            idx = r + c * rows
            if idx < total:
                key, val = items[idx]
                name = val[1][:15]
                cell = f"[{Fore.GREEN}{key.rjust(2)}{Style.RESET_ALL}] {name.ljust(15)}"
                line += f" {cell} "
        print(line)
    
    print(f"\n{Fore.WHITE}Type {Fore.CYAN}'help'{Fore.WHITE} for list, {Fore.RED}'back'{Fore.WHITE} to change language, {Fore.RED}'exit'{Fore.WHITE} to quit.")

def translate_engine():
    print(f"{Fore.YELLOW}>>> NOVEC TRANSLATOR v4.0 (pro) <<<")
    
    while True:
        # Step 1: Select target language
        print(f"\nChoose target language (Enter 1-70 or ISO code like 'fr')")
        cyanboot_animation("""
              ████████       ███████████████████                  ████████          ███████████
            ████   ████      ████           ████████████         ████  ████       █████
           ████     ████     ████           ████      ███       ████    ████      █████
          ████       ████    ████           ████████████       ████      ████     ████ ██████
         ████         ████   ████           ████      ███     ████        ████    ████      ████
        ████           ████  ████           ████       ███   ████          ████   ████      ████
       ████              ███████            ████        ███████             ████████   ████████                                                                                     
""", 0.000078)
        print(f"Tip: Type {Fore.CYAN}'help'{Style.RESET_ALL} to see the full list.")
        
        choice = input(f"{Fore.CYAN}Target Language > {Style.RESET_ALL}").strip().lower()
        
        if choice == 'exit':
            break
        if choice == 'help':
            display_help()
            continue
            
        # Detect target language from input
        target_lang = choice
        lang_display = choice
        if choice in SUPPORTED_LANGS:
            target_lang, lang_display = SUPPORTED_LANGS[choice]
            
        print(f"\n{Fore.GREEN}[Active Mode: Translating to {lang_display}]{Style.RESET_ALL}")
        print(f"(Type your text. Type {Fore.YELLOW}'back'{Style.RESET_ALL} to change target language)")

        # Step 2: Loop for continuous text translation
        while True:
            text = input(f"{Fore.MAGENTA}Input Text > {Style.RESET_ALL}").strip()
            
            if not text: continue
            if text.lower() == 'back': break
            if text.lower() == 'exit': return 
            if text.lower() == 'help':
                display_help()
                continue

            try:
                # Perform translation
                translator = GoogleTranslator(source='auto', target=target_lang)
                result = translator.translate(text)
                
                # Print result UI
                print(f"{Fore.BLUE}─" * 50)
                print(f"{Fore.CYAN}Source:{Fore.WHITE} {text}")
                print(f"{Fore.GREEN}Result:{Fore.YELLOW} {result}")
                print(f"{Fore.BLUE}─" * 50)
            except Exception:
                print(f"{Fore.RED}[!] Error: Translation failed. Check internet or language code.{Style.RESET_ALL}")





class NovecVectorFlame:
    def __init__(self, width=75, height=35):
        self.width = width
        self.height = height
        self.size = width * height
        self.heat_map = [0] * self.size
        
        # Max heat level
        self.max_heat = 50 
        
        # Generates a smooth professional color gradient matching the uploaded image:
        # Black -> Dark Red -> Bright Red -> Orange -> Yellow -> White
        self.palette = self._generate_palette()
        
        # Density characters: "@" is the core (white/yellow), "." is the smoke (red)
        self.chars = " ..::--==++**##@@"

    def _generate_palette(self):
        palette = []
        for i in range(self.max_heat + 1):
            ratio = i / self.max_heat
            if ratio < 0.2:
                # Black to Dark Red
                r, g, b = int(ratio * 5 * 180), 0, 0
            elif ratio < 0.5:
                # Dark Red to Bright Orange
                r = 255
                g = int((ratio - 0.2) * 3.33 * 150)
                b = 0
            elif ratio < 0.8:
                # Orange to Yellow
                r = 255
                g = 150 + int((ratio - 0.5) * 3.33 * 105)
                b = 0
            else:
                # Yellow to White
                r = 255
                g = 255
                b = int((ratio - 0.8) * 5 * 255)
            palette.append(f"rgb({r},{g},{b})")
        return palette

    def _inject_fuel(self, step):
        center_x = self.width // 2
        bottom_y = self.height - 1
        
        for x in range(self.width):
            # Distance from center
            dist = abs(x - center_x)
            base_fuel = self.max_heat - (dist * 1.8)
            wave1 = math.sin(x * 0.4 + step) * 8
            wave2 = math.cos(x * 0.2 - step * 1.5) * 5
            
            # Combine logic
            fuel = int(base_fuel + wave1 + wave2)
            if fuel < 0: fuel = 0
            if fuel > self.max_heat: fuel = self.max_heat
            
            # Inject into the bottom row
            self.heat_map[bottom_y * self.width + x] = fuel

    def _update_fire(self):
        """Calculates the upward movement and cooling of the fire."""
        center_x = self.width // 2
        
        for x in range(self.width):
            for y in range(1, self.height):
                src_idx = y * self.width + x
                heat = self.heat_map[src_idx]
                
                if heat > 0:
                    dist_from_center = abs(x - center_x)
                    forced_cooling = int(dist_from_center / 8) 
                    
                    # Random decay for flickering
                    decay = random.randint(0, 2) + forced_cooling
                    
                    # Wind: Fire tends to pull towards the center at the top
                    if x < center_x:
                        wind = random.randint(0, 1)  # Blow right
                    elif x > center_x:
                        wind = random.randint(-1, 0) # Blow left
                    else:
                        wind = random.randint(-1, 1) # Blow randomly
                        
                    dst_idx = (y - 1) * self.width + (x + wind)
                    
                    # Apply new heat safely
                    if 0 <= dst_idx < self.size:
                        new_heat = heat - decay
                        self.heat_map[dst_idx] = new_heat if new_heat > 0 else 0
                else:
                    self.heat_map[(y - 1) * self.width + x] = 0

    def generate_frame(self):
        """Converts the heat map into a Rich Text object for rendering."""
        frame = Text()
        for y in range(self.height):
            for x in range(self.width):
                heat = self.heat_map[y * self.width + x]
                
                if heat <= 0:
                    frame.append(" ")
                else:
                    color = self.palette[heat]
                    # Map heat to character density
                    char_idx = int((heat / self.max_heat) * (len(self.chars) - 1))
                    frame.append(self.chars[char_idx], style=color)
            if y < self.height - 1:
                frame.append("\n")
        return frame

def lua():
    os.system('cls' if os.name == 'nt' else 'clear')
    console.print("[bold cyan]🔥 NOVEC STYLIZED FLAME ENGINE initialized... (Press Ctrl+C to quit)[/]\n")
    
    flame = NovecVectorFlame(width=75, height=35)
    step = 0.0
    
    try:
        with Live(flame.generate_frame(), refresh_per_second=24, screen=False) as live:
            while True:
                flame._inject_fuel(step)
                flame._update_fire()
                live.update(flame.generate_frame())
                step += 0.3
                time.sleep(0.02)
                
    except KeyboardInterrupt:
        console.print("\n[bold cyan]Animation stopped. Returning to HUB...[/]")





def novec_editor():
    # 1. Khởi tạo thư mục lưu trữ trên máy tính thật
    data_folder = "Novec_Data"
    if not os.path.exists(data_folder):
        os.makedirs(data_folder)

    clear_screen()
    print(f"{HEADER}--- Hệ thống NOVEC CLI đang khởi động Editor ---{ENDC}")
    time.sleep(0.5)
    
    filename_input = input("Nhập tên file (VD: tailieu.txt): ").strip()
    if not filename_input:
        filename_input = "unnamed.txt"
    
    file_path = os.path.join(data_folder, filename_input)
    content = []

    # 2. Đọc file nếu đã tồn tại
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.readlines()

    clear_screen()
    draw_interface(filename_input, len(content))

    # Hiển thị nội dung cũ nếu có
    for i, line in enumerate(content):
        print(f"{i+1:02d} | {line.strip()}")

    # 3. Chế độ soạn thảo
    while True:
        try:
            current_line_num = len(content) + 1
            user_input = input(f"{current_line_num:02d} | ")

            # Lệnh điều khiển kiểu cổ điển
            if user_input.lower() == ":wq": # Write and Quit
                break
            elif user_input.lower() == ":q": # Quit without saving
                confirm = input("Bạn chưa lưu! Vẫn muốn thoát? (y/n): ")
                if confirm.lower() == 'y':
                    return
                else:
                    continue
            
            content.append(user_input + "\n")
        except KeyboardInterrupt:
            break

    # 4. Lưu trực tiếp vào ổ cứng
    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(content)
    
    print(f"\n{OKBLUE}[Hệ thống]{ENDC} Đã lưu file tại: {os.path.abspath(file_path)}")
    print("Cảm ơn bạn đã sử dụng NOVEC Editor!")
    time.sleep(2)  
import os
import time

def play_game():
    # 1. Kho dữ liệu cốt truyện (Ví dụ 3 chương đầu)
    story = {
        "start": {
            "text": "Bạn đang code NOVEC OS thì bỗng nhiên bị hút vào thế giới số. Bạn thấy 3 ngả đường.",
            "choices": {"1": "Vào Rừng HTML", "2": "Qua Sông CSS", "3": "Lên Núi Python"},
            "next": {"1": "html_forest", "2": "css_river", "3": "python_mountain"}
        },
        "html_forest": {
            "text": "Trong Rừng HTML, một con quái vật 'Bug-Tag' hiện ra. Nó có 2 đầu!",
            "choices": {"1": "Dùng '<div>' để nhốt nó", "2": "Dùng '<a>' để liên kết nó đi", "3": "Dùng '<span>' để chia nó ra"},
            "next": {"1": "hero_ending", "2": "html_trapped", "3": "html_bug_free"}
        },
        # Việt có thể thêm các chương tiếp theo ở đây...
    }

    current_state = "start"

    # --- VÒNG LẶP CHÍNH ---
    while True:
        # A. Xóa màn hình cho sạch
        os.system('cls' if os.name == 'nt' else 'clear')
        

        print("-" * 60) # Thêm dòng kẻ cho đẹp

        node = story[current_state]
        
        # C. Hiển thị cốt truyện
        print(f"\n{node['text']}\n")
        
        # D. Hiển thị các lựa chọn
        for key, value in node['choices'].items():
            print(f"[{key}[/cite: cyan]] {value}")
        
        choice = input("\nLựa chọn của bạn (1/2/3) hoặc 'q' để thoát: ")

        if choice == 'q':
            break
        
        if choice in node['next']:
            current_state = node['next'][choice]
            
            # Kiểm tra xem đã đến kết thúc chưa
            if current_state not in story:
                print(f"\n--- KẾT THÚC: {current_state.replace('_', ' ').upper()} ---")
                input("\nNhấn Enter để quay lại Menu...")
                break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại!")
            time.sleep(1)

# Gọi game chạy thử



import psutil

def novec_taskkill(target, force=False):
    """
    Hàm mô phỏng taskkill /f của Windows
    """
    try:
        # 1. Tìm tiến trình theo PID (Số)
        if target.isdigit():
            p = psutil.Process(int(target))
            name = p.name()
            if force:
                p.kill() # Ép buộc dừng (Force)
                return f"[SUCCESS] Đã ép buộc dừng (Force Kill) PID: {target} ({name})"
            else:
                p.terminate() # Đóng an toàn
                return f"[SUCCESS] Đã gửi lệnh đóng an toàn cho PID: {target} ({name})"

        # 2. Tìm và đóng theo Tên (Ví dụ: notepad.exe)
        else:
            count = 0
            for proc in psutil.process_iter(['name']):
                if proc.info['name'].lower() == target.lower():
                    if force:
                        proc.kill()
                    else:
                        proc.terminate()
                    count += 1
            
            if count > 0:
                mode = "ép buộc dừng" if force else "đóng an toàn"
                return f"[SUCCESS] Đã {mode} {count} tiến trình '{target}'"
            else:
                return f"[ERROR] Không tìm thấy tiến trình nào tên: {target}"

    except psutil.AccessDenied:
        return "[ERROR] Quyền truy cập bị từ chối! Việt cần chạy NOVEC với quyền Admin."
    except psutil.NoSuchProcess:
        return "[ERROR] Tiến trình này đã biến mất hoặc không tồn tại."
    except Exception as e:
        return f"[ERROR] Lỗi hệ thống: {str(e)}"


def toan_hoc():
    
    yellowboot_animation("""

          ████████                ██████             ██████  ███████████████      ███
        ████    ████            ████  ███          ███  ███     ███      ███      ███
         ████    ████         ████    ███        ███    ███     ███      ███      ███
          ████    ████       ████     ███      ████████████     ███      ████████████
           ████    ████     ████      ███    ███        ███     ███      ███      ███
            ████    ████   ████       ███  ███          ███     ███      ███      ███
             ████    █████████        ██████            ███████████      ███      ███

                     N-MATH CLI (c)Nguyễn Lý Nam Việt. All rights reserved.                                                                                                        
""", 0.0051) 
    while True:    
        console.print("\n[bold magenta]─── NOVEC MATH ───[/bold magenta]")
        console.print("[1] Algebra (Basic Math)")
        console.print("[2] Geometry (Shapes)")
        console.print("[3] UNIT CONVERTER")
        console.print("[4] EXIT")
        
        choice = input("\nSelect category (1-3): ").strip()
    
        if choice == '1':
            console.print("\n[bold cyan]─── ALGEBRA MENU ───[/bold cyan]")
            console.print("[A] Basic Math (Expressions)")
            console.print("[B] Proportional Relationships (Tỉ lệ)")
            console.print("[C] Interest rate(Lãi Suất)")
            console.print("[D] fractional value of a number(giá trị phân số của 1 số)")
            console.print("[E] Business Math (Lợi nhuận & Doanh thu)")
            console.print("[F] Univariate Polynomials (Đa thức một biến - Toán 7)")
            console.print("[G] Advanced Number Theory (ƯCLN, BCNN, Prime, Find X)")
            console.print("[H] 7 MEMORABLE IDENTITIES")
            console.print("[I] 7 MEMORABLE IDENTITIES")
            sub_choice = input("Select (A-F): ").lower().strip()

            if sub_choice == 'a':
                console.print("[yellow]Enter expression (e.g: 5 + 10 * 2):[/yellow]")
                expr = input(">> ")
                try:
                    result = eval(expr, {"__builtins__": None}, {"math": math, "sum": sum, "pow": pow})
                    console.print(Panel(f"[bold green]Result: {result}[/]", title="Basic Math", border_style="cyan"))
                except:
                    console.print("[bold red]Error:[/] Invalid expression!")

            elif sub_choice == 'b':
                console.print("\n[bold yellow][1] Direct Proportion (Tỉ lệ thuận: y = k.x)")
                console.print("[2] Inverse Proportion (Tỉ lệ nghịch: y = a/x)[/bold yellow]")
                prop_type = input("Select type (1-2): ").strip()

                if prop_type == '1':
                    console.print("[cyan]Formula: y = k * x[/cyan]")
                    k = float(input("Enter constant k: "))
                    x = float(input("Enter x to find y: "))
                    console.print(Panel(f"[bold green]Result y = {k * x}[/]", title="flect Proportion", border_style="green"))
                
                elif prop_type == '2':
                    console.print("[cyan]Formula: y = a / x[/cyan]")
                    a = float(input("Enter constant a: "))
                    x = float(input("Enter x (must be != 0) to find y: "))
                    if x != 0:
                        console.print(Panel(f"[bold green]Result y = {a / x}[/]", title="Inverse Proportion", border_style="yellow"))
                    else:
                        console.print("[bold red]Error:[/] x cannot be zero!")
            elif sub_choice == 'c':
                console.print("[1] interest/year | [2] interest/yield")
                sub = input("Choose: ")
                val = float(input("Enter funds(gốc): "))
                val2 = float(input("Enter percent(phần trăm/năm): "))
                
                if sub == '1':
                    console.print(f"[bold green]your profits : {val + val * (val2 / 100)}[/]")
                else:
                    val1 = float(input("Enter product price(a): "))
                    val3 = float(input("Enter selling price: "))
                    console.print(f"[bold green]Your yield   : {(val - val1) - val3 }[/]")
                    
            elif sub_choice == 'd':
                console.print("\n[bold cyan]─── FRACTION PROBLEMS (Bài toán Phân số) ───[/bold cyan]")
                console.print("[1] Find fractional value of a number (Tìm giá trị phân số của một số)")
                console.print("[2] Find a number from its fractional value (Tìm một số khi biết giá trị phân số)")
                
                sub = input("Choose (1-2): ").strip()
                
                # Nhập phân số chung cho cả 2 trường hợp
                m = float(input("Enter numerator m (Tử số): "))
                n = float(input("Enter denominator n (Mẫu số): "))
                
                if n == 0:
                    console.print("[bold red]Error:[/] Denominator (n) cannot be zero!")
                else:
                    fraction = m / n
                    
                    if sub == '1':
                        # Bài toán: Tính m/n của số a
                        a = float(input(f"Enter the number to find {m}/{n} of: "))
                        result = a * fraction
                        console.print(Panel(f"Value of {m}/{n} of {a} is: [bold green]{result}[/]", title="Result", border_style="green"))
                    
                    elif sub == '2':
                        # Bài toán: Biết m/n của một số là b, tìm số đó
                        b = float(input(f"Enter the known value (b), where {m}/{n} of x = b: "))
                        if m == 0:
                            console.print("[bold red]Error:[/] Cannot find original number if numerator is zero!")
                        else:
                            result = b / fraction
                            console.print(Panel(f"The original number (x) is: [bold green]{result}[/]", title="Result", border_style="yellow"))
            elif sub_choice == 'e':
                console.print("\n[bold cyan]─── BUSINESS MATH (Toán Kinh Doanh) ───[/bold cyan]")
                console.print("[1] Profit/Yield (Lợi nhuận trên số lượng)")
                console.print("[2] Total Revenue/Day (Tổng doanh thu ngày)")
                sub = input("Choose (1-2): ").strip()
                
                # Nhập các thông số cơ bản
                a = float(input("Enter price of raw materials (Vốn gốc): "))
                b = float(input("Enter selling price (Giá bán): "))
                c = float(input("Enter quantity/sales (Số lượng sản phẩm): "))
                
                if sub == '1':
                    # Lợi nhuận = (Giá bán - Vốn) * Số lượng
                    profit = (b - a) * c
                    console.print(Panel(f"Your total profit is: [bold green]{profit}[/]", 
                                        title="Profit Calculation", border_style="green"))
                elif sub == '2':
                    # Doanh thu ngày = (Giá bán - Vốn) * Số lượng mỗi ca * Số ca (d)
                    d = float(input("Enter number of shifts/cycles (Số ca/vòng quay): "))
                    total_yield = (b - a) * c * d
                    console.print(Panel(f"Your total daily yield is: [bold green]{total_yield}[/]", 
                                        title="Daily Revenue", border_style="yellow"))
                else:
                    console.print("[bold red]Error:[/] Invalid sub-choice!")     
            elif sub_choice == 'f':
                import re
                console.print("\n[bold cyan]─── UNIVARIATE POLYNOMIALS (Đa thức một biến) ───[/bold cyan]")
                console.print("Example format: 2x^3 - 5x^2 + x - 7")
                poly_str = input("Enter polynomial P(x): ").replace(" ", "").lower()
                
                # Hàm phân tích đa thức thành Dictionary {số mũ: hệ số}
                def parse_poly(poly):
                    # Tìm các hạng tử (ví dụ: -5x^2, +3x, -7)
                    terms = re.findall(r'[+-]?[^+-]+', poly)
                    data = {}
                    for term in terms:
                        if 'x' in term:
                            if '^' in term:
                                coeff, exp = term.split('x^')
                            else:
                                coeff, exp = term.split('x'), 1
                                coeff = coeff[0]
                            
                            # Xử lý hệ số trống như +x hoặc -x
                            c = 1.0 if not coeff or coeff == '+' else (-1.0 if coeff == '-' else float(coeff))
                            e = int(exp)
                        else:
                            c, e = float(term), 0
                        data[e] = data.get(e, 0) + c
                    return data

                try:
                    poly_data = parse_poly(poly_str)
                    exponents = sorted(poly_data.keys(), reverse=True)
                    
                    console.print(f"\n[yellow]Phân tích đa thức:[/yellow]")
                    console.print(f" * Bậc của đa thức: [bold green]{max(exponents)}[/bold green]")
                    console.print(f" * Hệ số cao nhất: [bold green]{poly_data[max(exponents)]}[/bold green]")
                    console.print(f" * Hệ số tự do: [bold green]{poly_data.get(0, 0)}[/bold green]")
                    
                    # Tính giá trị đa thức tại x
                    x_val = float(input("\nEnter x to calculate P(x): "))
                    result = sum(c * (x_val**e) for e, c in poly_data.items())
                    
                    console.print(Panel(f"P({x_val}) = [bold green]{result}[/]", 
                                        title="Polynomial Value", border_style="magenta"))
                except Exception as e:
                    console.print("[bold red]Error:[/] Invalid formatted polynomial!")    
            elif sub_choice == 'g':
                console.print("\n[bold cyan]─── ADVANCED NUMBER THEORY ───[/bold cyan]")
                console.print("[1] GCD & LCM (ƯCLN & BCNN)")
                console.print("[2] Prime Number Checker (Kiểm tra số nguyên tố)")
                console.print("[3] Linear Equation Solver (Giải phương trình ax + b = 0)")
                
                adv_choice = input("Select (1-3): ").strip()

                if adv_choice == '1':
                    try:
                        a = int(input("Enter number a: "))
                        b = int(input("Enter number b: "))
                        gcd = math.gcd(a, b)
                        lcm = abs(a * b) // gcd if gcd != 0 else 0
                        console.print(Panel(f"Greatest Common Divisor (GCD): [bold green]{gcd}[/]\nLeast Common Multiple (LCM): [bold yellow]{lcm}[/]", 
                                            title="GCD & LCM Result", border_style="cyan"))
                    except ValueError:
                        console.print("[bold red]Error:[/] Please enter valid integers!")

                elif adv_choice == '2':
                    try:
                        num = int(input("Enter a number to check: "))
                        if num < 2:
                            is_prime = False
                        else:
                            is_prime = True
                            for i in range(2, int(math.sqrt(num)) + 1):
                                if num % i == 0:
                                    is_prime = False
                                    break
                        
                        status = "[bold green]is a PRIME number[/]" if is_prime else "[bold red]is NOT a prime number[/]"
                        console.print(Panel(f"The number {num} {status}", title="Prime Checker", border_style="magenta"))
                    except ValueError:
                        console.print("[bold red]Error:[/] Please enter a valid integer!")

                elif adv_choice == '3':
                    console.print("[yellow]Equation format: ax + b = 0[/yellow]")
                    try:
                        a = float(input("Enter coefficient a: "))
                        b = float(input("Enter coefficient b: "))
                        if a == 0:
                            if b == 0:
                                result_text = "Infinite solutions (Vô số nghiệm)"
                            else:
                                result_text = "No solution (Vô nghiệm)"
                        else:
                            x = -b / a
                            result_text = f"Solution x = {x}"
                        
                        console.print(Panel(f"[bold green]{result_text}[/]", title="Equation Solver", border_style="green"))
                    except ValueError:
                        console.print("[bold red]Error:[/] Please enter valid numbers!")        



            # --- ALGEBRAIC IDENTITIES (Hằng đẳng thức đáng nhớ - Lớp 8) ---
            elif sub_choice == 'h':
                console.print("\n[bold cyan]─── 7 MEMORABLE IDENTITIES (Hằng Đẳng Thức) ───[/bold cyan]")
                console.print("[1] (A+B)²          [2] (A-B)²          [3] A²-B²")
                console.print("[4] (A+B)³          [5] (A-B)³")
                console.print("[6] A³+B³           [7] A³-B³")
                
                id_choice = input("\nSelect Identity (1-7): ").strip()
                
                try:
                    A = float(input("Enter value A: "))
                    B = float(input("Enter value B: "))
                    
                    result = 0
                    formula_display = ""
                    expansion = ""

                    if id_choice == '1':
                        result = A**2 + 2*A*B + B**2
                        formula_display = "(A + B)² = A² + 2AB + B²"
                        expansion = f"({A} + {B})² = {A**2} + {2*A*B} + {B**2}"
                    
                    elif id_choice == '2':
                        result = A**2 - 2*A*B + B**2
                        formula_display = "(A - B)² = A² - 2AB + B²"
                        expansion = f"({A} - {B})² = {A**2} - {2*A*B} + {B**2}"

                    elif id_choice == '3':
                        result = (A - B) * (A + B)
                        formula_display = "A² - B² = (A - B)(A + B)"
                        expansion = f"{A}² - {B}² = ({A-B})({A+B})"

                    elif id_choice == '4':
                        result = A**3 + 3*(A**2)*B + 3*A*(B**2) + B**3
                        formula_display = "(A + B)³ = A³ + 3A²B + 3AB² + B³"
                        expansion = f"({A} + {B})³ = {A**3} + {3*(A**2)*B} + {3*A*(B**2)} + {B**3}"

                    elif id_choice == '5':
                        result = A**3 - 3*(A**2)*B + 3*A*(B**2) - B**3
                        formula_display = "(A - B)³ = A³ - 3A²B + 3AB² - B³"
                        expansion = f"({A} - {B})³ = {A**3} - {3*(A**2)*B} + {3*A*(B**2)} - {B**3}"

                    elif id_choice == '6':
                        result = (A + B) * (A**2 - A*B + B**2)
                        formula_display = "A³ + B³ = (A + B)(A² - AB + B²)"
                        expansion = f"{A}³ + {B}³ = ({A+B})({A**2} - {A*B} + {B**2})"

                    elif id_choice == '7':
                        result = (A - B) * (A**2 + A*B + B**2)
                        formula_display = "A³ - B³ = (A - B)(A² + AB + B²)"
                        expansion = f"{A}³ - {B}³ = ({A-B})({A**2} + {A*B} + {B**2})"

                    # Hiển thị kết quả cực đẹp với Panel
                    console.print(Panel(
                        f"[bold yellow]Formula:[/] {formula_display}\n"
                        f"[bold cyan]Expansion:[/] {expansion}\n"
                        f"[bold green]Final Result:[/] {result}",
                        title="Identity Expansion",
                        border_style="magenta"
                    ))
                    
                except ValueError:
                    console.print("[bold red]Error:[/] Please enter valid numbers!")





        elif choice == '2':
            console.print("\n[bold cyan]─── GEOMETRY MENU (Diện tích & Thể tích) ───[/bold cyan]")
            console.print("[A] Square (Hình vuông)      [B] Circle (Hình tròn)")
            console.print("[C] Triangle (Hình tam giác) [D] Rhombus (Hình thoi)")
            console.print("[E] Trapezoid (Hình thang)   [F] Parallelogram (Hình bình hành)")
            console.print("[G] Cube (Hình lập phương)   [H] Radius & Diameter (R <-> D)")
            console.print("[I] TRIGONOMETRY")
            
            geo_choice = input("\nSelect shape (A-H): ").lower().strip()

            # --- HÌNH VUÔNG ---
            if geo_choice == 'a':
                a = float(input("Enter side length (a): "))
                console.print(Panel(f"Area: {a*a}\nPerimeter: {a*4}", title="Square", border_style="green"))

            # --- HÌNH TRÒN ---
            elif geo_choice == 'b':
                r = float(input("Enter radius (r): "))
                area = math.pi * r**2
                peri = 2 * math.pi * r
                console.print(Panel(f"Area: {area:.2f}\nCircumference: {peri:.2f}", title="Circle", border_style="yellow"))

            # --- HÌNH TAM GIÁC ---
            elif geo_choice == 'c':
                base = float(input("Enter base (đáy): "))
                height = float(input("Enter height (chiều cao): "))
                console.print(Panel(f"Area: {(base * height) / 2}", title="Triangle", border_style="red"))

            # --- HÌNH THOI ---
            elif geo_choice == 'd':
                d1 = float(input("Enter diagonal 1 (đường chéo 1): "))
                d2 = float(input("Enter diagonal 2 (đường chéo 2): "))
                console.print(Panel(f"Area: {(d1 * d2) / 2}", title="Rhombus", border_style="magenta"))

            # --- HÌNH THANG ---
            elif geo_choice == 'e':
                a = float(input("Enter top base (đáy nhỏ): "))
                b = float(input("Enter bottom base (đáy lớn): "))
                h = float(input("Enter height (chiều cao): "))
                console.print(Panel(f"Area: {((a + b) * h) / 2}", title="Trapezoid", border_style="blue"))

            # --- HÌNH BÌNH HÀNH ---
            elif geo_choice == 'f':
                base = float(input("Enter base (đáy): "))
                height = float(input("Enter height (chiều cao): "))
                console.print(Panel(f"Area: {base * height}", title="Parallelogram", border_style="cyan"))

            # --- HÌNH LẬP PHƯƠNG (Tính thể tích) ---
            elif geo_choice == 'g':
                a = float(input("Enter edge length (cạnh): "))
                console.print(Panel(f"Volume: {a**3}\nSurface Area: {6 * (a**2)}", title="Cube", border_style="white"))

            # --- BÁN KÍNH & ĐƯỜNG KÍNH ---
            elif geo_choice == 'h':
                console.print("[1] Radius -> Diameter | [2] Diameter -> Radius")
                sub = input("Choose: ")
                val = float(input("Enter value: "))
                if sub == '1':
                    console.print(f"[bold green]Diameter (D) = {val * 2}[/]")
                else:
                    console.print(f"[bold green]Radius (R) = {val / 2}[/]")
            # --- TRIGONOMETRY (Lượng giác - Toán 9) ---
            elif geo_choice == 'i':
                console.print("\n[bold cyan]─── TRIGONOMETRY ENGINE ───[/bold cyan]")
                console.print("[1] Calculate Sin, Cos, Tan from Angle")
                console.print("[2] Find Side Length (Biết góc và 1 cạnh)")
                console.print("[3] Simple Area by Sine (Diện tích tam giác khi biết góc kẹp)")
                
                tri_choice = input("\nSelect option (1-3): ").strip()

                if tri_choice == '1':
                    deg = float(input("Enter angle in degrees (Nhập độ): "))
                    rad = math.radians(deg)
                    s = math.sin(rad)
                    c = math.cos(rad)
                    # Tan không xác định tại các điểm lẻ của 90 độ
                    t = math.tan(rad) if deg % 180 != 90 else "Undefined"
                    
                    console.print(Panel(
                        f"Angle: [bold yellow]{deg}°[/]\n"
                        f"● Sin: [bold green]{s:.4f}[/]\n"
                        f"● Cos: [bold green]{c:.4f}[/]\n"
                        f"● Tan: [bold green]{t if isinstance(t, str) else round(t, 4)}[/]",
                        title="Trigonometric Ratios", border_style="magenta"
                    ))

                elif tri_choice == '2':
                    console.print("[yellow]Find opposite side (Tìm cạnh đối) using Sin[/yellow]")
                    hyp = float(input("Enter hypotenuse length (Cạnh huyền): "))
                    deg = float(input("Enter angle (Góc nhọn): "))
                    opp = hyp * math.sin(math.radians(deg))
                    console.print(Panel(f"Opposite side length: [bold green]{opp:.4f}[/]", 
                                        title="Result", border_style="green"))

                elif tri_choice == '3':
                    console.print("[yellow]Formula: S = 1/2 * a * b * sin(C)[/yellow]")
                    a = float(input("Enter side a: "))
                    b = float(input("Enter side b: "))
                    angle = float(input("Enter angle between a and b (độ): "))
                    area = 0.5 * a * b * math.sin(math.radians(angle))
                    console.print(Panel(f"Triangle Area: [bold green]{area:.4f}[/]", 
                                        title="Area Result", border_style="blue"))        
                  
        elif choice == '3':
            console.print("\n[bold cyan]─── UNIT CONVERTER (Đổi đơn vị) ───[/bold cyan]")
            console.print("[A] Length (Độ dài: m, cm, km...)")
            console.print("[B] Area (Diện tích: m2, cm2, ha...)")
            console.print("[C] Volume (Thể tích: m3, l, ml...)")
            console.print("[D] Weight (Khối lượng: kg, g, tấn...)")
            console.print("[E] Time (Thời gian: h, m, s...)")
            console.print("[F] Speed, Distance, Time (Vận tốc, Quãng đường, Thời gian)")
            console.print("[G] Celsius to Fahrenheit. ")
            unit_choice = input("\nSelect category (A-F): ").lower().strip()
            val = float(input("Enter value to convert: "))

            # --- ĐỘ DÀI (Gốc là mét - m) ---
            if unit_choice == 'a':
                console.print("[yellow]Units: [1]km [2]m [3]cm [4]mm[/yellow]")
                fr = input("From unit: ")
                to = input("To unit: ")
                # Quy đổi về mét
                m_rates = {"1": 1000, "2": 1, "3": 0.01, "4": 0.001}
                result = val * m_rates[fr] / m_rates[to]
                console.print(Panel(f"[bold green]{val} -> {result}[/]", title="Length Converter"))

            # --- DIỆN TÍCH (Gốc là m2) ---
            elif unit_choice == 'b':
                console.print("[yellow]Units: [1]km2 [2]m2 [3]dm2 [4]cm2 [5]ha[/yellow]")
                fr = input("From: ")
                to = input("To: ")
                area_rates = {"1": 1000000, "2": 1, "3": 0.01, "4": 0.0001, "5": 10000}
                result = val * area_rates[fr] / area_rates[to]
                console.print(Panel(f"[bold green]{result}[/]", title="Area Converter"))

            # --- THỂ TÍCH (Gốc là m3 hoặc Lít) ---
            elif unit_choice == 'c':
                console.print("[yellow]Units: [1]m3 [2]dm3(Lít) [3]cm3(ml)[/yellow]")
                fr = input("From: ")
                to = input("To: ")
                vol_rates = {"1": 1000, "2": 1, "3": 0.001}
                result = val * vol_rates[fr] / vol_rates[to]
                console.print(Panel(f"[bold green]{result}[/]", title="Volume Converter"))

            # --- CÂN NẶNG (Gốc là kg) ---
            elif unit_choice == 'd':
                console.print("[yellow]Units: [1]tấn [2]tạ [3]kg [4]g[/yellow]")
                fr = input("From: ")
                to = input("To: ")
                w_rates = {"1": 1000, "2": 100, "3": 1, "4": 0.001}
                result = val * w_rates[fr] / w_rates[to]
                console.print(Panel(f"[bold green]{result}[/]", title="Weight Converter"))

            # --- THỜI GIAN (Gốc là giây - s) ---
            elif unit_choice == 'e':
                console.print("[yellow]Units: [1]Day [2]Hour [3]Min [4]Sec[/yellow]")
                fr = input("From: ")
                to = input("To: ")
                t_rates = {"1": 86400, "2": 3600, "3": 60, "4": 1}
                result = val * t_rates[fr] / t_rates[to]
                console.print(Panel(f"[bold green]{result}[/]", title="Time Converter"))     
            elif unit_choice == 'f':
                console.print("\n[bold cyan]─── MOTION CALCULATOR (Bài toán Chuyển động) ───[/bold cyan]")
                console.print("[1] Find Distance (Tìm s)  | [2] Find Time (Tìm t) | [3] Find Speed (Tìm v)")
                sub = input("Choose (1-3): ").strip()

                if sub == '1':
                    # s = v * t
                    v = float(input("Enter speed v (km/h hoặc m/s): "))
                    t = float(input("Enter time t (h hoặc s): "))
                    console.print(Panel(f"Distance (s) = v * t = [bold green]{v * t}[/]", title="Result", border_style="green"))
                
                elif sub == '2':
                    # t = s / v
                    s = float(input("Enter distance s: "))
                    v = float(input("Enter speed v (must be != 0): "))
                    if v != 0:
                        console.print(Panel(f"Time (t) = s / v = [bold green]{s / v}[/]", title="Result", border_style="yellow"))
                    else:
                        console.print("[bold red]Error:[/] Speed cannot be zero!")
                
                elif sub == '3':
                    # v = s / t
                    s = float(input("Enter distance s: "))
                    t = float(input("Enter time t (must be != 0): "))
                    if t != 0:
                        console.print(Panel(f"Speed (v) = s / t = [bold green]{s / t}[/]", title="Result", border_style="cyan"))
                    else:
                        console.print("[bold red]Error:[/] Time cannot be zero!")    
            elif unit_choice == 'g':
                console.print("\n[bold white]UNIT CATEGORIES:[/]")
                console.print(" [1] Temperature (Độ C & Độ F)")
                category_choice = console.input("\n[bold cyan]Select category: [/]").strip()

                if category_choice == '1':
                    console.print("\n    [bold yellow]TEMPERATURE OPTIONS:[/]")
                    console.print("    [white]1. Celsius to Fahrenheit (C > F)[/]")
                    console.print("    [white]2. Fahrenheit to Celsius (F > C)[/]")
                    temp_sub_choice = console.input("\n    [bold cyan]Choose conversion (1/2): [/]").strip()
                    if temp_sub_choice == '1':
                        try:
                            celsius = float(console.input("    [bold white]Enter temperature in °C: [/]"))
                            fahrenheit = (celsius * 9/5) + 32

                            console.print(f"\n    [bold cyan]Result:[/] [white]{celsius}°C[/] ➜ [bold yellow]{fahrenheit:.2f}°F[/]")
                            if fahrenheit >= 100:
                                console.print("    [bold red]Warning: High heat![/]")
                            elif fahrenheit <= 32:
                                console.print("    [bold blue]Notice: Freezing temperature.[/]")
                        except ValueError:
                            console.print("    [bold red]Error: Please enter a valid number.[/]")



                    elif temp_sub_choice == '2':
                        try:
                            fahrenheit = float(console.input("    [bold white]Enter temperature in °F: [/]"))
                                # Công thức: C = (F - 32) / 1.8
                            celsius = (fahrenheit - 32) * 5/9

                            console.print(f"\n    [bold cyan]Result:[/] [white]{fahrenheit}°F[/] ➜ [bold yellow]{celsius:.2f}°C[/]")

                            if celsius >= 37.5:
                                console.print("    [bold red]Health Alert: Potential fever level.[/]")
                        except ValueError:
                            console.print("    [bold red]Error: Invalid numerical input.[/]")
                    else:
                        console.print("    [bold red]Invalid sub-choice![/]")
                else:
                    console.print("    [bold red]Invalid category choice![/]")                  
        elif choice == '4' or choice == 'exit':
            console.print("[red]Exiting N-MATH...[/]")
            break      
def google_gateway():
    colorama.init(autoreset=True)
    print_ = (f"""
      
        {Fore.BLUE}   ██████╗  {Fore.RED} ██████╗  {Fore.YELLOW} ██████╗  {Fore.BLUE} ██████╗  {Fore.GREEN}██╗     {Fore.RED}███████╗   {Fore.BLUE}██║    
        {Fore.BLUE}  ██╔════╝  {Fore.RED}██╔═══██╗ {Fore.YELLOW}██╔═══██╗ {Fore.BLUE}██╔════╝  {Fore.GREEN}██║     {Fore.RED}██╔════╝   {Fore.BLUE}██║    
        {Fore.BLUE}  ██║  ███╗ {Fore.RED}██║   ██║ {Fore.YELLOW}██║   ██║ {Fore.BLUE}██║  ███╗ {Fore.GREEN}██║     {Fore.RED}█████╗     {Fore.BLUE}██║    
        {Fore.BLUE}  ██║   ██║ {Fore.RED}██║   ██║ {Fore.YELLOW}██║   ██║ {Fore.BLUE}██║   ██║ {Fore.GREEN}██║     {Fore.RED}██╔══╝                         
        {Fore.BLUE}  ╚██████╔╝ {Fore.RED}╚██████╔╝ {Fore.YELLOW}╚██████╔╝ {Fore.BLUE}╚██████╔╝ {Fore.GREEN}███████╗{Fore.RED}███████╗   {Fore.BLUE}██║    
        {Fore.BLUE}   ╚═════╝  {Fore.RED} ╚═════╝  {Fore.YELLOW} ╚═════╝  {Fore.BLUE} ╚═════╝  {Fore.GREEN}╚══════╝{Fore.RED}╚══════╝   {Fore.BLUE}══╝    
        {Fore.WHITE}        >>> Type 'exit' to exit Google CLI <<<                                                                                        
       
    """)
    print("\n")

    # 3. QUAN TRỌNG: Dùng .splitlines() để tách thành từng dòng
    # Sau đó in từng DÒNG thay vì từng KÝ TỰ
    for line in print_.splitlines():
        if line.strip(): # Bỏ qua các dòng trống nếu có
            print(line)
            sys.stdout.flush() 
            time.sleep(0.12) # Tốc độ rơi từng dòng
    while True:
        try:
            # Dấu nhắc lệnh riêng cho chế độ tìm kiếm
            query = input(f"\n{Fore.GREEN}Search Google or type URL{Fore.WHITE} $> ").strip()

            # Kiểm tra lệnh thoát để quay về menu chính của NOVEC
            if query.lower() in ['exit', 'quit', 'm.back', 'thoat']:
                print(f"{Fore.YELLOW}>>> Closing the Search Module... Return to NOVEC.")
                time.sleep(0.5)
                break # Thoát vòng lặp này để quay về hàm main

            if not query:
                continue

            if query.lower() == 'cls':
                os.system('cls' if os.name == 'nt' else 'clear')
                continue

            # Xử lý: Nếu gõ tên miền trực tiếp (vd: google.com) thì mở web, ngược lại thì tìm kiếm
            if "." in query and " " not in query:
                url = query if query.startswith("http") else "https://" + query
                print(f"{Fore.MAGENTA}[!] Truy cập trực tiếp: {url}")
            else:
                url = f"https://www.google.com/search?q={query}"
                print(f"{Fore.CYAN}[!] Đang tìm '{query}' trên Google...")

            webbrowser.open(url)
            print(f"{Fore.GREEN}[OK] The browser is open.")

        except KeyboardInterrupt:
            break
themes = {
    "novec": {"prompt": Fore.CYAN, "text": Fore.WHITE, "alert": Fore.RED},
    "matrix": {"prompt": Fore.GREEN, "text": Fore.GREEN, "alert": Fore.LIGHTGREEN_EX},
    "hacker": {"prompt": Fore.MAGENTA, "text": Fore.LIGHTMAGENTA_EX, "alert": Fore.YELLOW},
    "cyber": {"prompt": Fore.YELLOW, "text": Fore.CYAN, "alert": Fore.MAGENTA},
    "classic": {"prompt": Fore.WHITE, "text": Fore.WHITE, "alert": Fore.RED}
}

# Biến lưu theme hiện tại (Mặc định là novec)
current_theme = "novec"

DIGITS = {
    '0': ["███", "█ █", "█ █", "█ █", "███"],
    '1': ["  █", "  █", "  █", "  █", "  █"],
    '2': ["███", "  █", "███", "█  ", "███"],
    '3': ["███", "  █", "███", "  █", "███"],
    '4': ["█ █", "█ █", "███", "  █", "  █"],
    '5': ["███", "█  ", "███", "  █", "███"],
    '6': ["███", "█  ", "███", "█ █", "███"],
    '7': ["███", "  █", "  █", "  █", "  █"],
    '8': ["███", "█ █", "███", "█ █", "███"],
    '9': ["███", "█ █", "███", "  █", "███"],
    ':': ["   ", " █ ", "   ", " █ ", "   "],
    ' ': ["   ", "   ", "   ", "   ", "   "]
}
def big_clock():
    try:
        while True:
            # 1. Xóa màn hình giống Linux Mint
            os.system('cls' if os.name == 'nt' else 'clear')
            
            # 2. Lấy thời gian hiện tại
            now = datetime.now().strftime("%H:%M:%S")
            
            # 3. Chuẩn bị 5 dòng để in (vì mỗi số cao 5 dòng)
            lines = ["", "", "", "", ""]
            
            for char in now:
                # Nếu Việt chưa định nghĩa đủ số, nó sẽ dùng tạm ký tự thường
                digit_lines = DIGITS.get(char, [char]*5) 
                for i in range(5):
                    lines[i] += digit_lines[i] + "  " # Khoảng cách giữa các số

            # 4. In ra màn hình với màu Cyan đặc trưng của NOVEC
            print(Fore.CYAN + "\n" * 5) # Đẩy xuống giữa màn hình
            for line in lines:
                print(" " * 10 + line) # Căn lề trái 10 khoảng trắng
            
            print(Fore.WHITE + "\n\nNhấn Ctrl+C để quay lại NOVEC CLI...")
            
            # 5. Đợi đúng 1 giây rồi lặp lại
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\nĐang quay lại hệ thống...")

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import base64
import os

def generate_quantum_key(password: str, salt: bytes):
    """
    Tạo khóa từ mật khẩu của người dùng. 
    Sử dụng thuật toán PBKDF2 để chống tấn công vét cạn.
    """
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    return kdf.derive(password.encode())

def quantum_vault_engine(file_path, password, mode='encrypt'):
    # 1. Kiểm tra sự tồn tại của file
    if not os.path.exists(file_path):
        print(Fore.RED + f" [X] VAULT ERROR: Target '{file_path}' is missing.")
        return

    salt = b'\x17\x03\x20\x27_NOVEC' 

    try:
        key = generate_quantum_key(password, salt)
        iv = b'1234567890123456' # Khởi tạo vector (IV) cố định cho bản thử nghiệm
        
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())

        if mode == 'encrypt':
            print(Fore.CYAN + " [!] Initiating Quantum Multi-Layer Encryption...")
            
            with open(file_path, 'rb') as f:
                raw_data = f.read()

            # Padding: AES yêu cầu dữ liệu là bội số của 16 bytes
            padding_length = 16 - (len(raw_data) % 16)
            raw_data += bytes([padding_length]) * padding_length

            encryptor = cipher.encryptor()
            encrypted_data = encryptor.update(raw_data) + encryptor.finalize()

            # Lớp thứ 2: Chuyển sang Base64 để lưu trữ dạng văn bản
            final_output = base64.b64encode(encrypted_data)

            with open(file_path + ".nvec", 'wb') as f:
                f.write(final_output)
            
            # Xóa file gốc để bảo mật (Optional)
            # os.remove(file_path)
            print(Fore.GREEN + f" [OK] File locked into Vault: {file_path}.nvec")

        elif mode == 'decrypt':
            print(Fore.CYAN + " [!] Accessing Quantum Vault Content...")
            
            with open(file_path, 'rb') as f:
                encoded_data = f.read()

            # Giải mã lớp Base64
            encrypted_data = base64.b64decode(encoded_data)

            decryptor = cipher.decryptor()
            decrypted_data = decryptor.update(encrypted_data) + decryptor.finalize()

            # Gỡ Padding
            padding_length = decrypted_data[-1]
            final_data = decrypted_data[:-padding_length]

            # Lưu lại file gốc (bỏ đuôi .nvec)
            original_path = file_path.replace(".nvec", "")
            with open(original_path, 'wb') as f:
                f.write(final_data)
            
            print(Fore.GREEN + f" [OK] File restored: {original_path}")

    except Exception as e:
        print(Fore.RED + f" [X] VAULT CRITICAL ERROR: Unauthorized access or corrupted data.")
        print(Style.DIM + f" Details: {e}")
def novec_calendar():
    """NOVEC Calendar - Professional Event Manager with Smart Date Parsing"""
    
    # Initialize primary time variables
    now = datetime.now()
    view_year = now.year
    view_month = now.month
    
    # Database configuration
    db_file = "novec_events.json"
    
    def load_events():
        """Handles database loading with integrity checks"""
        if os.path.exists(db_file):
            try:
                with open(db_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return data if isinstance(data, dict) else {}
            except (json.JSONDecodeError, IOError):
                return {}
        return {}

    def save_events(events_dict):
        """Standardized save function for persistent data"""
        try:
            with open(db_file, "w", encoding="utf-8") as f:
                json.dump(events_dict, f, ensure_ascii=False, indent=4)
        except IOError as e:
            console.print(f"[bold red]Critical Error saving database: {e}[/]")

    def parse_smart_date(input_str, current_m, current_y):
        """
        Parses multiple date formats: DD, DD-MM-YYYY, DD/MM/YYYY, DD.MM.YYYY
        Returns: (year, month, day) or None
        """
        # Case 1: Only day is provided (e.g., "15")
        if input_str.isdigit():
            day = int(input_str)
            if 1 <= day <= calendar.monthrange(current_y, current_m)[1]:
                return current_y, current_m, day
            return None

        # Case 2: Full date with separators (-, /, .)
        patterns = [
            r"(\d{1,2})-(\d{1,2})-(\d{4})",
            r"(\d{1,2})/(\d{1,2})/(\d{4})",
            r"(\d{1,2})\.(\d{1,2})\.(\d{4})"
        ]
        
        for pattern in patterns:
            match = re.match(pattern, input_str)
            if match:
                d, m, y = map(int, match.groups())
                try:
                    # Validate if the date is real
                    datetime(y, m, d)
                    return y, m, d
                except ValueError:
                    return None
        return None

    events = load_events()

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # 1. RENDER CALENDAR CORE
        cal_table = Table(
            box=box.SIMPLE_HEAVY, 
            show_edge=False, 
            expand=False, 
            header_style="bold cyan"
        )
        
        for day_name in ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]:
            cal_table.add_column(day_name, justify="center", width=4)

        month_cal = calendar.monthcalendar(view_year, view_month)
        for week in month_cal:
            row_data = []
            for day in week:
                if day == 0:
                    row_data.append("")
                else:
                    date_key = f"{view_year}-{view_month:02d}-{day:02d}"
                    is_today = (view_year == now.year and view_month == now.month and day == now.day)
                    has_event = date_key in events and len(events[date_key]) > 0
                    
                    display_text = str(day)
                    if has_event: display_text += "•"
                        
                    if is_today:
                        row_data.append(f"[bold white on cyan] {display_text} [/]")
                    elif has_event:
                        row_data.append(f"[bold bright_cyan]{display_text}[/]")
                    else:
                        row_data.append(f"[white]{display_text}[/]")
            cal_table.add_row(*row_data)

        # 2. UI ASSEMBLY
        header_text = f"--- {calendar.month_name[view_month].upper()} {view_year} ---"
        
        ui_layout = Table.grid(padding=0)
        ui_layout.add_row(Align.center(f"\n[bold bright_cyan]{header_text}[/]\n"))
        ui_layout.add_row(Align.center(cal_table))
        ui_layout.add_row(Align.left("\n[bold cyan]EVENTS (ÉVÉNEMENTS):[/]"))
        
        # Event list rendering logic
        event_table = Table(box=None, show_header=False, expand=False)
        event_table.add_column("Date", style="bold cyan", width=12)
        event_table.add_column("Details", style="white")
        
        found_events = False
        for d_key in sorted(events.keys()):
            # Only show events for the currently viewed month
            if d_key.startswith(f"{view_year}-{view_month:02d}"):
                for msg in events[d_key]:
                    event_table.add_row(f"{d_key[-2:]} {calendar.month_abbr[view_month]}", f"➜ {msg}")
                    found_events = True
        
        if not found_events:
            event_table.add_row("", "[dim]No scheduled events for this period.[/]")
        
        ui_layout.add_row(event_table)

        # Main Display
        console.print("\n")
        console.print(Align.center(Panel(
            ui_layout, 
            border_style="cyan", 
            padding=(1, 3), 
            title="[bold white] NOVEC CALENDAR v4.0 [/]", 
            expand=False
        )))

        # 3. MINIMALIST USER GUIDE (Requested change: No panel, cyan/white)
        console.print(Align.center(
            "[bold cyan][: Prev Month, ]:Next Month [/]"
            "[bold cyan]t: Today, +: Add, q: Quit[/]"
        ))
        
        # 4. COMMAND LOGIC
        user_cmd = console.input("\n[bold cyan] ➜ Action: [/]").strip().lower()
        
        if user_cmd == '[':
            view_month -= 1
            if view_month == 0:
                view_month = 12
                view_year -= 1
        elif user_cmd == ']':
            view_month += 1
            if view_month == 13:
                view_month = 1
                view_year += 1
        elif user_cmd == 't':
            view_year, view_month = now.year, now.month
        elif user_cmd == '+':
            console.print("[dim]Supported: 15 OR 11-01-1990 OR 11/01/1991 OR 11.01.1990[/]")
            raw_date = console.input("[bold white] Enter date: [/]").strip()
            parsed = parse_smart_date(raw_date, view_month, view_year)
            
            if parsed:
                y, m, d = parsed
                evt_msg = console.input(f"[bold cyan] Event for {d:02d}/{m:02d}/{y}: [/]").strip()
                if evt_msg:
                    key = f"{y}-{m:02d}-{d:02d}"
                    if key not in events: events[key] = []
                    events[key].append(evt_msg)
                    save_events(events)
                    console.print("[bold cyan]✔ Event stored successfully![/]")
                    time.sleep(1)
            else:
                console.print("[bold red]Invalid date format! Action cancelled.[/]")
                time.sleep(1.5)
        elif user_cmd == 'q':
            break

        
def novec_print(content, color=Fore.WHITE):
    global line_counter
    if isinstance(content, list):
        for line in content:
            print(color + str(line))
            line_counter += 1
    else:
        # Nếu là chuỗi bình thường
        print(color + str(content))
        line_counter += 1

def novec_qr_creator():
    """Tạo mã QR in trực tiếp lên màn hình đen CMD"""
    os.system('cls' if os.name == 'nt' else 'clear')
    
    noidung = input(Fore.YELLOW + "Enter web link/domain (VD: https://novecs.info) hoặc Văn bản: ").strip()
    if not noidung:
        return

    print(Fore.GREEN + f"\nĐang nén dữ liệu '{noidung}' vào ma trận...\n")
    time.sleep(1)

    qr = qrcode.QRCode(version=1, box_size=1, border=2)
    qr.add_data(noidung)
    qr.make(fit=True)

    qr.print_ascii(invert=True) 

    print(Fore.CYAN + "\n[+] Complete!")
    input(Fore.WHITE + "Press Enter to return Menu...")

def novec_organizer(target_path="."):
    folders = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".heic", ".tiff", ".ico"],
        "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".csv", ".epub", ".rtf", ".odt"],
        "Programming": [".py", ".js", ".html", ".css", ".cpp", ".c", ".h", ".cs", ".java", ".php", ".sh", ".bat", ".json", ".xml", ".md", ".sql"],
        "Media": [".mp3", ".wav", ".flac", ".m4a", ".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", ".webm"],
        "Apps": [".exe", ".msi", ".apk", ".dmg", ".bin", ".app"],
        "Compressed": [".zip", ".rar", ".7z", ".tar", ".gz", ".iso"],
        "Design-3D": [".psd", ".ai", ".fig", ".blend", ".obj", ".stl", ".fbx"],
        "Novec-System": [".nvec", ".config", ".ini", ".log", ".bak"] # Đã thêm đuôi .nvec của bạn
    }

    # Kiểm tra đường dẫn có tồn tại không
    if not os.path.exists(target_path):
        print(Fore.WHITE + f"[!] Error: Path '{target_path}' does not exist.")
        return

    print(Fore.WHITE + f"[*] Novec-Organizer is cleaning: {os.path.abspath(target_path)}")

    count = 0
    # 2. Vòng lặp quét tất cả các file
    for filename in os.listdir(target_path):
        filepath = os.path.join(target_path, filename)

        # Bỏ qua nếu là thư mục hoặc chính file script này
        if os.path.isdir(filepath):
            continue

        # Lấy đuôi file
        ext = os.path.splitext(filename)[1].lower()

        # 3. Kiểm tra file thuộc nhóm nào và di chuyển
        moved = False
        for folder_name, extensions in folders.items():
            if ext in extensions:
                dest_folder = os.path.join(target_path, folder_name)
                
                # Tạo thư mục nếu chưa có
                if not os.path.exists(dest_folder):
                    os.makedirs(dest_folder)
                
                # Di chuyển file vào
                shutil.move(filepath, os.path.join(dest_folder, filename))
                print(Fore.WHITE + f" -> Moved: {filename} to {folder_name}")
                count += 1
                moved = True
                break
        
        # Nếu file lạ không thuộc nhóm nào, bỏ qua hoặc cho vào folder 'Others'
        if not moved:
            others_folder = os.path.join(target_path, "Others")
            if not os.path.exists(others_folder):
                os.makedirs(others_folder)
            shutil.move(filepath, os.path.join(others_folder, filename))
            count += 1
    print(Fore.WHITE + f" ✔ Done! Organized {count} files.")



USER_DATA_FILE = "novec_users.json"

def load_users():
    """Load user list from JSON file"""
    if not os.path.exists(USER_DATA_FILE):
        return [] 
    try:
        with open(USER_DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_user(username):
    users = load_users() 
    if username not in users:
        users.append(username) 
        with open(USER_DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(users, f, indent=4)

def login_system():
    os.system('cls' if os.name == 'nt' else 'clear')

    users = load_users()
    
    while True:
        username = input(Fore.WHITE + " ENTER NAME: ").strip().upper()

        if not username:
            username == ("Davis")
            continue

        if username in users:
            # Recognized user path
            print(Fore.GREEN + f"\n [RECOGNIZED] Access Granted.")
            print(Fore.WHITE + f" Welcome back, Agent {username}!")
        else:
            # New user path
            save_user(username)
            print(Fore.MAGENTA + f"\n [NEW IDENTITY] Profile created for '{username}'.")
            print(Fore.WHITE + f" Welcome to NOVEC Operation, Agent {username}.")

        time.sleep(1.5)
        return username
cpu_usage = psutil.cpu_percent(interval=0.5)
ram = psutil.virtual_memory()
disk = shutil.disk_usage("/")
uptime = round((time.time() - psutil.boot_time())/3600, 1)



def winlg():
    tgb = psutil.boot_time() 
    ht = datetime.fromtimestamp(tgb)
    uptime = datetime.now() - ht
    # Định dạng lại thành: X hours, Y minutes
    uptime_str = f"{uptime.days}d {uptime.seconds // 3600}h {(uptime.seconds // 60) % 60}m"
    try:
        res_cmd = "wmic path Win32_VideoController get CurrentHorizontalResolution,CurrentVerticalResolution"
        res_raw = subprocess.check_output(res_cmd, shell=True).decode().split()
        resolution = f"{res_raw[2]}x{res_raw[3]}"
    except:
        resolution = "Unknown"
    c1 = "#00adef" 
    c2 = "#0089d0" 
    c3 = "#0068b7"
    c4 = "#004a99"

    logo_text = Text()
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("████████████████████████████████  ", style=c1)
    logo_text.append("████████████████████████████████\n", style=c2)
    logo_text.append("            \n") 
    
    # Khối dưới
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    logo_text.append("████████████████████████████████  ", style=c3)
    logo_text.append("████████████████████████████████\n", style=c4)
    uname = platform.uname()
    svmem = psutil.virtual_memory()
    info_text = Text()
    
    # Tên người dùng và máy (Dòng đầu tiên thường nổi bật trong neofetch)
    user = os.getlogin() if hasattr(os, 'getlogin') else "user"
    info_text.append(f"{user}", style="bold #00adef")
    info_text.append("@", style="white")
    info_text.append(f"{uname.node}\n", style="bold #00adef")
    info_text.append("-" * (len(user) + len(uname.node) + 1) + "\n", style="white")
    
    fields = [
        ("OS", f"{uname.system} {uname.release} {platform.architecture()[0]}"),
        ("Host", uname.node),
        ("Kernel", platform.version().split()[0]),
        ("Uptime", uptime_str),
        ("Resolution", resolution),
        ("CPU", f"{psutil.cpu_count(logical=False)} Cores @ {psutil.cpu_freq().max:.0f}MHz"),
        ("Memory", f"{svmem.used // (1024**2)}MB / {svmem.total // (1024**2)}MB"),
        ("Disk", f"{psutil.disk_usage('/').percent}% Used"),
        ("Python", platform.python_version()),
        ("Project", f"NOVEC-CLI v{ver}"),
    ]
    
    for label, value in fields:
        info_text.append(f"{label}: ", style="bold #00adef")
        info_text.append(f"{value}\n", style="white")

    # 3. Sử dụng Table Grid để trình bày
    grid = Table.grid(expand=False, padding=4)
    grid.add_column(justify="left", vertical="middle") # Cột logo
    grid.add_column(justify="left", vertical="middle") # Cột thông tin
    
    grid.add_row(logo_text, info_text)

    # Hiển thị
    console.print("\n")
    console.print(grid)
    console.print("\n")





SUPPORTED_CURRENCIES = {
    "Asia & Middle East": {
        "VND": "Vietnamese Dong",
        "JPY": "Japanese Yen",
        "CNY": "Chinese Yuan",
        "KRW": "South Korean Won",
        "THB": "Thai Baht",
        "SGD": "Singapore Dollar",
        "INR": "Indian Rupee",
        "IDR": "Indonesian Rupiah",
        "MYR": "Malaysian Ringgit",
        "PHP": "Philippine Peso",
        "TWD": "Taiwan Dollar",
        "HKD": "Hong Kong Dollar",
        "SAR": "Saudi Riyal",
        "AED": "UAE Dirham",
        "ILS": "Israeli Shekel",
        "QAR": "Qatari Riyal"
    },
    "Europe": {
        "EUR": "Euro (EU)",
        "GBP": "British Pound",
        "CHF": "Swiss Franc",
        "RUB": "Russian Ruble",
        "SEK": "Swedish Krona",
        "NOK": "Norwegian Krone",
        "DKK": "Danish Krone",
        "PLN": "Polish Zloty",
        "TRY": "Turkish Lira",
        "HUF": "Hungarian Forint",
        "CZK": "Czech Koruna",
        "RON": "Romanian Leu"
    },
    "Americas": {
        "USD": "US Dollar",
        "CAD": "Canadian Dollar",
        "BRL": "Brazilian Real",
        "MXN": "Mexican Peso",
        "ARS": "Argentine Peso",
        "CLP": "Chilean Peso",
        "COP": "Colombian Peso",
        "PEN": "Peruvian Sol",
        "UYU": "Uruguayan Peso",
        "VES": "Venezuelan Bolívar"
    },
    "Oceania": {
        "AUD": "Australian Dollar",
        "NZD": "New Zealand Dollar",
        "FJD": "Fijian Dollar",
        "PGK": "Papua New Guinean Kina",
        "SBD": "Solomon Islands Dollar",
        "TOP": "Tongan Pa'anga",
        "VUV": "Vanuatu Vatu",
        "WST": "Samoan Tala"
    },
    "Africa": {
        "ZAR": "South African Rand",
        "EGP": "Egyptian Pound",
        "NGN": "Nigerian Naira",
        "KES": "Kenyan Shilling",
        "MAD": "Moroccan Dirham",
        "GHS": "Ghanaian Cedi",
        "DZD": "Algerian Dinar",
        "UGX": "Ugandan Shilling",
        "ETB": "Ethiopian Birr",
        "TND": "Tunisian Dinar"
    }
}

def get_exchange_rates(base_currency):
    """Fetch exchange rate data from API with expanded support"""
    try:
        # API này hỗ trợ hầu hết các mã tiền tệ trên thế giới
        url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
        response = requests.get(url, timeout=5)
        return response.json().get("rates")
    except:
        return None





def uti():
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Tiêu đề chính
    console.print("\n")
    console.print(Align.center("[bold cyan]═══ NOVEC UTILITIES PRO ═══[/]"))
    console.print(Align.center("[italic white]Simplify your digital life[/]\n"))
    


    console.print("   [bold cyan]calendar[/]  [white]➜ Novec Calendar & Events[/]")
    console.print("   [bold cyan]nedt[/]      [white]➜ Novec Studio (Text Editor/Encryption)[/]")
    console.print("   [bold cyan]m.health[/]  [white]➜ Health Tracker & Medical AI[/]")
    console.print("   [bold cyan]m.1[/]       [white]➜ Local Weather Updates[/]")
    console.print("   [bold cyan]m.4[/]       [white]➜ Global Currency Converter[/]")
    console.print("   [bold cyan]bitcoin[/]   [white]➜ Bitcoin Exchange Rate Online[/]")
    console.print("   [bold cyan]m.trans[/]   [white]➜ Novec Translator 70 Language[/]\n")
    console.print("   [bold cyan]m.tc[/]      [white]➜ Novec Count Time[/]\n")
    console.print("   [bold cyan]winlg[/]     [white]➜ Display information about your Windows computer.[/]\n")
    console.print("   [bold cyan]pythonitt[/] [white]➜ Introduction to the Python programming language.[/]\n")

    
    # Hướng dẫn nhanh
    console.print("[bold cyan] TIP:[/] [white]Type the command name above and press Enter to start.[/]")
    console.print("[bold cyan] EXIT:[/] [white]Type 'exit' to return to the main shell.[/]\n")





def money():
    os.system('cls' if os.name == 'nt' else 'clear')
    
    console.print(Panel.fit(
        "[bold cyan]💱 NOVEC GLOBAL MONEY CONVERTER[/]\n[italic white]Real-time exchange rates for 60+ countries across all continents[/]",
        border_style="bright_blue"
    ))

    console.print(f"[bold yellow]💡 How to use (Simple for everyone):[/]")
    console.print("  - Just type: [green]Amount Currency[/] (Example: [cyan]100 USD[/])")
    console.print("  - We support: [cyan]VND, JPY, EUR, GBP, CNY, KRW, and many more...[/]")
    console.print("  - Exit: Press [bold red]CTRL + C[/] to clear and return.\n")

    try:
        while True:
            try:
                user_input = console.input("[bold magenta]Novec-Money> [/]").strip().upper()
                if not user_input: continue

                parts = user_input.split()
                if len(parts) != 2:
                    console.print("[bold red][!] Please type like this: 50 USD[/]")
                    continue

                amount = float(parts[0])
                base_curr = parts[1]

                with console.status(f"[bold blue]Fetching global rates for {base_curr}...[/]"):
                    rates = get_exchange_rates(base_curr)

                if not rates:
                    console.print("[bold red][!] Could not find rates for this currency or No Internet![/]")
                    continue

                table = Table(title=f"Exchange Report: {amount:,.2f} {base_curr}", title_style="bold green", header_style="bold white")
                table.add_column("Region", style="bold cyan", justify="center")
                table.add_column("Currency (Country)", style="white")
                table.add_column("Value", style="bold yellow", justify="right")
                table.add_section()

                for continent, countries in SUPPORTED_CURRENCIES.items():
                    is_first = True
                    # Lọc những quốc gia có trong dữ liệu trả về từ API
                    available_countries = {k: v for k, v in countries.items() if k in rates}
                    
                    if not available_countries: continue

                    for code, name in available_countries.items():
                        val = amount * rates[code]
                        val_fmt = f"{val:,.2f} {code}"
                        
                        if is_first:
                            table.add_row(continent, f"{code} - {name}", val_fmt)
                            is_first = False
                        else:
                            table.add_row("", f"{code} - {name}", val_fmt)
                    table.add_section()

                console.print(table)
                console.print("[dim italic]Enter another amount or press Ctrl+C to quit.[/]\n")

            except ValueError:
                console.print("[bold red][!] Error: Please enter a number first![/]")
            except Exception as e:
                console.print(f"[bold red][!] An error occurred: {e}[/]")

    except KeyboardInterrupt:
        os.system('cls' if os.name == 'nt' else 'clear')
        console.print("[bold cyan]Novec-Money:[/] Workspace cleared successfully. 👋")
        time.sleep(1)






def show_system_info():
    sys_text = f"""
    [ SYSTEM DIAGNOSTICS ]
    ----------------------------------
    OS KERNEL : NOVEC v26.17
    CPU LOAD  : {cpu_usage}%
    RAM USAGE : {ram.percent}% ({round(ram.used/1073741824, 1)}GB/total)
    STORAGE   : {round(disk.free/1073741824, 1)}GB available
    UPTIME    : {uptime} hours
    STATUS    : KERNEL_OPERATIONAL
    ----------------------------------
    """
    return sys_text

# Dictionary to store NOVEC environment variables
novec_env_vars = {
    "user": "Viet",
    "version": "1.21",
    "status": "active"
}

import os
import re
import time
from colorama import Fore, Style # Giả định Việt đã import colorama ở đầu file chính

def auto_register_nvec():
    """Tự động đăng ký đuôi .nvec với Windows cho người dùng hiện tại."""
    try:
        current_path = os.path.abspath(sys.argv[0])
        # 1. Khai báo đuôi .nvec
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\.nvec") as key:
            winreg.SetValue(key, "", winreg.REG_SZ, "NovecScript")
        
        # 2. Khai báo lệnh mở file (Cầm theo đường dẫn file %1)
        cmd_path = r"Software\Classes\NovecScript\shell\open\command"
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, cmd_path) as key:
            if current_path.endswith('.py'):
                open_cmd = f'python "{current_path}" "%1"'
            else:
                open_cmd = f'"{current_path}" "%1"'
            winreg.SetValue(key, "", winreg.REG_SZ, open_cmd)
    except:
        pass

def get_full_content(url):
    """Hàm đào sâu lấy 100% nội dung bài báo"""
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        response = requests.get(url, timeout=10, headers=headers)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Tập trung vào khu vực chứa nội dung chính của các báo Việt Nam
        # VNExpress: class fck_detail | Tuổi Trẻ: id main-content-body | Thanh Niên: class detail-cnd
        content_area = soup.find('article') or soup.find(class_='fck_detail') or soup.find(id='main-content-body')
        
        if content_area:
            paragraphs = content_area.find_all('p')
        else:
            paragraphs = soup.find_all('p')

        # Lọc lấy các đoạn văn thực sự (bỏ qua chú thích ảnh, quảng cáo ngắn)
        text_blocks = [p.get_text().strip() for p in paragraphs if len(p.get_text().strip()) > 60]
        
        if not text_blocks:
            return "Unable to extract full text. Please check the source link."
            
        return "\n\n   ".join(text_blocks)
    except Exception as e:
        return f"Connection error while fetching content: {e}"





def novec_compiler_engine(file_path):
    if not os.path.exists(file_path):
        print(Fore.RED + f"[!] ERROR: File '{file_path}' not found.")
        return

    # Extract file metadata
    file_name = os.path.basename(file_path)
    base_name = os.path.splitext(file_name)[0]
    extension = os.path.splitext(file_name)[1].lower()

    try:
        # CASE 1: PYTHON FILES
        if extension == ".py":
            print(Fore.WHITE + "[1/2] Checking environment for PyInstaller...")
            # Auto-install/upgrade pyinstaller quietly
            subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pyinstaller"], 
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            print(Fore.WHITE + "[2/2] Packing into a single EXE file...")
            dist_cmd = f'"{sys.executable}" -m PyInstaller --onefile --console "{file_path}"'
            result = subprocess.run(dist_cmd, shell=True)
            
            if result.returncode == 0:
                print(Fore.GREEN + f"[SUCCESS] Executable created in 'dist' folder.")
            else:
                print(Fore.RED + "[FAILED] PyInstaller encountered an error.")

        # CASE 2: C++ FILES
        elif extension == ".cpp":
            print(Fore.WHITE + "[1/1] Compiling C++ via G++...")
            output_exe = f"{base_name}.exe"
            # Using -O3 for high-performance optimization
            compile_cmd = f'g++ "{file_path}" -o "{output_exe}" -O3'
            result = subprocess.run(compile_cmd, shell=True)
            
            if result.returncode == 0:
                print(Fore.GREEN + f"[SUCCESS] Compiled: {output_exe}")
            else:
                print(Fore.RED + "[FAILED] G++ not found or syntax error. Please install MinGW.")

        # CASE 3: C FILES
        elif extension == ".c":
            print(Fore.WHITE + "[1/1] Compiling C via GCC...")
            output_exe = f"{base_name}.exe"
            compile_cmd = f'gcc "{file_path}" -o "{output_exe}" -O3'
            result = subprocess.run(compile_cmd, shell=True)
            
            if result.returncode == 0:
                print(Fore.GREEN + f"[SUCCESS] Compiled: {output_exe}")
            else:
                print(Fore.RED + "[FAILED] GCC not found. Please install MinGW.")

        else:
            print(Fore.YELLOW + f"[!] Format '{extension}' is currently not supported by NOVEC-DISTRO.")

    except Exception as e:
        print(Fore.RED + f"[CRITICAL ERROR]: {str(e)}")

    print(Fore.WHITE + "--------------------------------------------------")






def news_stream():
    """Novec Deep Reader Pro - Full Content Experience"""
    os.system('cls' if os.name == 'nt' else 'clear')
    
    console.print("""[bright_red]
    
                 ████████                              
               ████   ████               █████████████████                    ████████████
              ████      ████            ████            ████                ████        ████
             ████         ████         ████              ████              ████
            ████            ████       ████ ██████████    ████            ████  █████████
           ████               ████     ████                ████          ████          ████
          ████                  ████   ████                 ████  ████  ████           ████
         ████                     ████████  ██████████        █████  █████     ██████████
                                                                         
              < Deep Reader Mode - Reading without Browser > BY: vnexpress.net, BBC, news.ycombinator.com  
    [/bright_red]""")

    rss_urls = [
        "https://vnexpress.net/rss/tin-moi-nhat.rss",
        "https://vnexpress.net/rss/the-gioi.rss",
        "https://feeds.bbci.co.uk/news/rss.xml", 
        "https://news.ycombinator.com/rss"
    ]

    seen_titles = set()

    try:
        while True:
            for url in rss_urls:
                feed = feedparser.parse(url)
                
                for entry in feed.entries[:8]: 
                    if entry.title not in seen_titles:
                        current_time = datetime.now().strftime("%H:%M:%S")
                        source = url.split('.')[1].upper() # Lấy tên nguồn (REUTERS, BBC...)
                        
                        # --- TIÊU ĐỀ TIẾNG ANH ---
                        console.print(f"\n[bold yellow]▶ HEADLINE: {entry.title.upper()}[/]")
                        console.print(f"[bold cyan]   TIME: {current_time} | SOURCE: {source}[/]")
                        console.print("-" * 60)

                        # --- NỘI DUNG CHI TIẾT ---
                        console.print("[bold white]   CONTENT:[/]")
                        
                        with console.status(f"[bold blue]Digging full report from {source}...[/]"):
                            # Vẫn dùng hàm get_full_content cũ để lấy nội dung full bài báo
                            full_article = get_full_content(entry.link)
                        
                        # In nội dung (Đã in hoa và format thụt lề)
                        console.print(f"\n{full_article}")
                        
                        console.print(f"\n[dim italic]🔗 Source Link: {entry.link}[/]")
                        console.print(f"[bold bright_red]{'='*80}[/]\n")

                        seen_titles.add(entry.title)
                        
                        # Điều hướng
                        console.print(f"[bold green]➜ PRESS [ENTER] FOR NEXT STORY[/] [dim](Ctrl+C to Exit)[/]", end="")
                        input()
                        
                        if len(seen_titles) > 200:
                            seen_titles.pop()

    except KeyboardInterrupt:
        os.system('cls' if os.name == 'nt' else 'clear')
        console.print("[bold bright_red]Novec-News:[/] Switching back to Terminal. Goodbye!")













        
class NovecTranslator:
    def __init__(self):
        # THÊM BỘ NHỚ BIẾN ĐỂ SỬA LỖI
        self.novecx_vars = {} 
        # GIỮ NGUYÊN TUYỆT ĐỐI BẢNG MÃ CỦA VIỆT
        self.CHAR_DICT = {
            'A': ',@z', 'B': '$c', 'C': '++', 'D': '@y', 'E': '","',
            'F': '/if', 'G': '@x', 'H': '$i', 'I': '1.', 'J': '@w',
            'K': 'hlt', 'L': '$k', 'M': '@v', 'N': 'ooooo3oeo4o3o0', 'O': '_',
            'P': '@u', 'Q': 'w%n', 'R': '$r', 'S': '@t', 'T': '$t',
            'U': 'u.\\', 'V': '@s!', 'W': '27*', 'X': '…!', 'Y': '@', 'Z': 'F*',
            '-': '~',
            'Á': ',@z1', 'À': ',@z2', 'Ả': ',@z3', 'Ã': ',@z4', 'Ạ': ',@z5',
            'Ă': 'aw*', 'Ắ': 'aw1', 'Ằ': 'aw2', 'Ẳ': 'aw3', 'Ẵ': 'aw4', 'Ặ': 'aw5',
            'Â': '+=@ZÂ', 'Ấ': '+=1', 'Ầ': '+=2', 'Ẩ': '+=3', 'Ẫ': '+=4', 'Ậ': '+=5',
            'É': '","1', 'È': '","2', 'Ẻ': '","3', 'Ẽ': '","4', 'Ẹ': '","5',
            'Ê': 'ee*', 'Ế': 'ee1', 'Ề': 'ee2', 'Ể': 'ee3', 'Ễ': 'ee4', 'Ệ': 'ee5',
            'Í': '1.1', 'Ì': '1.2', 'Ỉ': '1.3', 'Ĩ': '1.4', 'Ị': '1.5',
            'Ó': '_1', 'Ò': '_2', 'Ỏ': '_3', 'Õ': '_4', 'Ọ': '_5',
            'Ô': '+=_Ô', 'Ố': '+=_1', 'Ồ': '+=_2', 'Ổ': '+=_3', 'Ỗ': '+=_4', 'Ộ': '+=_5',
            'Ơ': 'or*', 'Ớ': 'or1', 'Ờ': 'or2', 'Ở': 'or3', 'Ỡ': 'or4', 'Ợ': 'or5',
            'Ú': 'u.1', 'Ù': 'u.2', 'Ủ': 'u.3', 'Ũ': 'u.4', 'Ụ': 'u.5',
            'Ư': 'ur*', 'Ứ': 'ur1', 'Ừ': 'ur2', 'Ử': 'ur3', 'Ữ': 'ur4', 'Ự': 'ur5',
            'Ý': '@1', 'Ỳ': '@2', 'Ỷ': '@3', 'Ỹ': '@4', 'Ỵ': '@5',
            'Đ': 'dd*'
        }
        self.SPECIAL_CHARS = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')']
        self.REVERSE_DICT = {v: k for k, v in self.CHAR_DICT.items()}
        self.SORTED_DECODE_KEYS = sorted(self.REVERSE_DICT.keys(), key=len, reverse=True)

    def encode_text(self, text):
        words = text.split(" ")
        encoded_words = []
        for word in words:
            if not word: continue
            if re.match(r'^-?\d+[\.,]\d+$', word):
                clean_num = word.replace(',', '.')
                int_p, frac_p = clean_num.split('.')
                formatted_int = int_p.zfill(2) 
                encoded_words.append(f"[1{formatted_int}{frac_p}]")
            elif re.match(r'^-?\d+$', word):
                num = int(word)
                if num == 0: encoded_words.append("[@]]")
                else:
                    prefix = "~" if num < 0 else ""
                    abs_num = abs(num)
                    parts = ""
                    if abs_num >= 10:
                        parts += f"{(abs_num // 10) - 1 if abs_num >= 20 else (abs_num // 5) - 1}@]"
                        remainder = abs_num % 10
                        if remainder > 0: parts += f"{remainder}@"
                    elif abs_num % 5 == 0:
                        parts += f"{abs_num // 5}@@]"
                    else:
                        parts += f"{abs_num}@,"
                    encoded_words.append(f"[{prefix}{parts}]")
            else:
                chars = ""
                for char in word:
                    u_char = char.upper()
                    if u_char in self.CHAR_DICT: chars += self.CHAR_DICT[u_char]
                    elif char in self.SPECIAL_CHARS: chars += f"((.{char}"
                    else: chars += char
                encoded_words.append(chars)
        return " ".join(encoded_words)

    def decode_text(self, encoded_text):
        words = encoded_text.split(" ")
        decoded_words = []
        for word in words:
            if not word: continue
            if word.startswith("[") and word.endswith("]"):
                core = word[1:-1]
                if core.startswith("1") and core.isdigit() and len(core) >= 4:
                    int_p = str(int(core[1:3]))
                    frac_p = core[3:]
                    decoded_words.append(f"{int_p}.{frac_p}")
                elif any(marker in core for marker in ["@]", "@,", "~"]):
                    is_neg = True if "~" in core else False
                    clean = core.replace("~", "")
                    if "@]" in clean:
                        parts = clean.split("@]")
                        val_str = parts[0].replace("@", "") 
                        val = (int(val_str) + 1) * 10 if val_str.isdigit() else 0
                        if len(parts) > 1 and "@" in parts[1]:
                            rem = parts[1].replace("@", "").replace(",", "")
                            val += int(rem) if rem.isdigit() else 0
                        decoded_words.append(str(-val if is_neg else val))
                    else:
                        val = clean.replace("@,", "").replace("@", "")
                        if val.isdigit(): decoded_words.append(str(-int(val) if is_neg else val))
                        else: decoded_words.append(core)
                else: decoded_words.append(core)
            else:
                decoded_words.append(self._decode_chars(word))
        return " ".join(decoded_words)

    def _decode_chars(self, word):
        temp = word
        for code in self.SORTED_DECODE_KEYS:
            if code in temp: temp = temp.replace(code, self.REVERSE_DICT[code])
        for char in self.SPECIAL_CHARS:
            spec = f"((.{char}"
            if spec in temp: temp = temp.replace(spec, char)
        return temp

    # THÊM HÀM XỬ LÝ LỆNH SCRIPT ĐỂ CHẠY FILE .NVEC
    def process_command(self, user_input):
        if user_input.startswith("v:") or user_input.startswith("vs:"):
            split_idx = user_input.find("=")
            if split_idx != -1:
                var_name = user_input[user_input.find(":") + 1 : split_idx].strip()
                raw_val = user_input[split_idx + 1:].strip()
                if user_input.startswith("vs:"):
                    self.novecx_vars[var_name] = raw_val.replace('"', '').replace("'", "")
                else:
                    expr = raw_val.replace('^', '**')
                    for v_n, v_v in self.novecx_vars.items():
                        if v_n in expr: expr = expr.replace(v_n, str(v_v))
                    self.novecx_vars[var_name] = eval(expr)
                print(f"{Fore.GREEN}[Stored]{Fore.WHITE} {var_name}")

        elif user_input.startswith("do "):
            expr = user_input[3:].strip().replace('^', '**')
            for v_n, v_v in self.novecx_vars.items():
                if v_n in expr: expr = expr.replace(v_n, str(v_v))
            print(f"{Fore.CYAN}>> {Fore.WHITE}{eval(expr)}")

        elif user_input.startswith("write("):
            raw_content = user_input[user_input.find("(") + 1 : user_input.rfind(")")].strip()
            if raw_content.startswith('"""') and raw_content.endswith('"""'):
                final_out = raw_content[3:-3]
            elif "*" in raw_content:
                parts = raw_content.split("*")
                text = parts[0].strip().strip('"').strip("'")
                mult = parts[1].strip()
                if mult == "inf":
                    try:
                        while True: print(text)
                    except KeyboardInterrupt: print(Fore.CYAN + "\n[Novecx]: Stopped.")
                    return
                else: final_out = text * int(mult)
            else:
                final_out = self.novecx_vars.get(raw_content, raw_content.strip('"').strip("'"))
            print(Fore.WHITE + str(final_out).replace('\\n', '\n'))

    def execute_nvec(self, file_path):
        """Hàm thực thi file .nvec dựa trên nhãn header"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                header = f.readline().strip()
                if header == "##NVEC_SCR_V1##":
                    for line in f: self.process_command(line.strip())
                elif header == "##NVEC_ENC_V1##":
                    for line in f: print(self.decode_text(line.strip()))
                else:
                    print(Fore.RED + " [X] ERROR: Unknown format.")
        except Exception as e:
            print(Fore.RED + f" [EXEC ERROR]: {e}")

    def convert_file_to_nvec(self, input_file):
        if not os.path.exists(input_file): return
        output_file = input_file + ".nvec"
        with open(input_file, 'r', encoding='utf-8') as f_in, open(output_file, 'w', encoding='utf-8') as f_out:
            f_out.write("##NVEC_ENC_V1##\n")
            for line in f_in: f_out.write(self.encode_text(line.replace('\n', '')) + "\n")
        print(Fore.WHITE + f" [OK] Encrypted saved to: {output_file}")

    def convert_script_to_nvec(self, input_file):
        if not os.path.exists(input_file): return
        output_file = input_file + ".nvec"
        with open(input_file, 'r', encoding='utf-8') as f_in, open(output_file, 'w', encoding='utf-8') as f_out:
            f_out.write("##NVEC_SCR_V1##\n")
            f_out.write(f_in.read())
        print(Fore.WHITE + f" [OK] Script saved to: {output_file}")

    def convert_nvec_to_txt(self, input_file):
        output_file = input_file.replace(".nvec", "")
        if output_file == input_file: output_file = "dec_" + input_file + ".txt"
        try:
            with open(input_file, 'r', encoding='utf-8') as f_in:
                header = f_in.readline().strip()
                with open(output_file, 'w', encoding='utf-8') as f_out:
                    if header == "##NVEC_ENC_V1##":
                        for line in f_in: f_out.write(self.decode_text(line.replace('\n', '')) + "\n")
                    elif header == "##NVEC_SCR_V1##":
                        f_out.write(f_in.read())
            print(Fore.WHITE + f" [OK] Processed to: {output_file}")
        except Exception as e: print(Fore.WHITE + f" [CRITICAL] {e}")

    def launch_menu(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.logo = """
                            
                             ████████               ██████████████    ██████████
                            ████   ████           ████              ████
                             ████   ████        ████                ████
                              ████   ████      ████    ███████████  ████ NVEC-1
    ███ ███ ██ █   █           ████   ████    ████                  ████
    █   █ █ █ █ █ █             ████   ████  ████                   ████
    ███ ███ █ █  █   ██          ████   ███████        ███████████    ██████████ 
                                
        CONVERT FILE .TXT TO ENCODED nvec-1. (c) Nguyễn Lý Nam Việt, All rights reserved            
        """
        print(Fore.CYAN + self.logo)
        print(Style.DIM + " [SYSTEM] Protocol: nvec-1 Quantum Mapping Activated.")
        print(Style.DIM + " [GUIDE]  'exit' to quit | 'E:' to Encode | 'D:' to Decode")
        print(Style.DIM + " [FILE]   'F-ENC:' for Text | 'F-SCR:' for Script | 'F-DEC:' to Open")


VALID_COMMANDS = ["python", "nedt", "nvec-1", "exit", "help", "clear", "matrixrain", "realtime", "novex", "fl", "tree", "ascii", "ptk", "color menu"]

def suggest_command(user_input):
    matches = difflib.get_close_matches(user_input, VALID_COMMANDS, n=1, cutoff=0.6)
    return matches[0] if matches else None



def starting_novec2():
    play_startup_sound("a\\Untitled332.wav")
    #temple_intro()
    time.sleep(1.5)
    startup_sequence(current_user)


    # --- 3. HIỆU ỨNG BOOT HỆ THỐNG ---
    os.system('cls' if os.name == 'nt' else 'clear')
    print( Fore.BLUE + f"... WELCOME TO NOVEC CLI v{ver}")
    print( Fore.BLUE + f"... LOGGED IN AS: {current_user.upper()}")
    loading_bar('Starting Novec-CLI', 442, 1.8, bar_size=50)
    os.system('cls' if os.name == 'nt' else 'clear')

    print("\n")
    menu()
    print(Fore.CYAN + f"... THE SYSTEM IS READY | WELCOME, {get_novec_greeting(current_user)} {current_user.upper()}!")
    print(Fore.CYAN + f"NOVEC CLI version {ver} {now2} {g}...(64 bit) run on {os_name} {os_version}")
    print(Fore.CYAN + f"Type 'help', 'uti', 'menu', 'menu3' for more information.! | (c) 2026 Nguyễn Lý Nam Việt. All rights reserved")
    whiteboot_animation(f"CPU LOAD  : {cpu_usage}%", 0.007)
    whiteboot_animation(f"RAM USAGE : {ram.percent}% ({round(ram.used/1073741824, 1)}GB/total)", 0.007)
    whiteboot_animation(f"STORAGE   : {round(disk.free/1073741824, 1)}GB available", 0.007)
    whiteboot_animation(f"UPTIME    : {uptime} hours", 0.007)
    print("\n")
    novec_line()
    print("\n"*2) 

def menu3():
    
    custom_style = questionary.Style([
        ('qmark', 'fg:#00ffff bold'),       # Dấu chấm hỏi màu Cyan
        ('question', 'fg:#ffffff bold'),    # Dòng chữ hỏi màu Trắng
        ('pointer', 'fg:#ff00ff bold'),     # Mũi tên trỏ chuột (>) màu Tím Neon
        ('highlighted', 'fg:#00ff00 bold'), # Mục đang được trỏ vào sẽ sáng màu Xanh Lá
        ('selected', 'fg:#ffff00'),         # Mục đã được chọn sẽ hiện màu Vàng
    ])

    # Tạo bảng chọn tự động cuộn
    lua_chon = questionary.select(
        "⌨️ TYPE M.number - Bạn muốn chạy module nào?",
        choices=[
            questionary.Separator("--- TIỆN ÍCH & CÔNG CỤ ---"),
            questionary.Choice("⛅ [1] CLI Weather app", value="m.1"),
            questionary.Choice("💻 [2] Novec CLI CS", value="m.2"),
            questionary.Choice("💱 [4] Currency conversion", value="m.4"),
            questionary.Choice("📝 [5] Novec TEXT", value="m.5"),
            questionary.Choice("❤️ [6] NOVEC HEALTH", value="m.6"),
            questionary.Choice("📝 [9] Novec TEXT (Bản 2)", value="m.9"),
            questionary.Choice("🔄 [13] Novec nvec conv", value="m.13"),
            questionary.Choice("📰 [17] NEWS", value="m.17"),
            questionary.Choice("🌤️ [18] WEATHER", value="m.18"),
            questionary.Choice("🖋️ [19] CLI TEXT EDITOR", value="m.19"),
            questionary.Choice("📅 [20] NOVEC CALENDAR", value="m.20"),
            questionary.Choice("📖 [23] NOVEC READFILE", value="m.23"),
            questionary.Choice("📊 [27] EXCEL-CLI", value="m.27"),

            questionary.Separator("--- TRÍ TUỆ NHÂN TẠO & INTERNET ---"),
            questionary.Choice("🤖 [24] GEMINI-CLI", value="m.24"),
            questionary.Choice("🌐 [25] GOOGLE-CLI", value="m.25"),

            questionary.Separator("--- GIẢI TRÍ & TRÒ CHƠI ---"),
            questionary.Choice("👾 [3] The Glitch in 2200", value="m.3"),
            questionary.Choice("🧠 [15] MEMORY GAME", value="m.15"),
            questionary.Choice("🃏 [21] FLIPMASTER GAME", value="m.21"),
            questionary.Choice("📻 [26] N.RADIO", value="m.26"),
            questionary.Choice("🏎️ [28] N.Racer", value="m.28"),
            questionary.Choice("🐎 [29] Horse racing", value="m.29"),
            questionary.Choice("🌵 [30] Dino runner", value="klmm"),
            questionary.Choice("    [31] TAKAI 2031", value="m.31"),
            questionary.Choice("    [32] TETRIS ", value="m.32"),

            questionary.Separator("--- HỆ THỐNG CAO CẤP ---"),
            questionary.Choice("⚙️ [7] SYSTEM(test)", value="m.7"),
            questionary.Choice("❓ [8/help] HELP", value="m.help"),
            questionary.Choice("🔧 [22/setting] SETTING", value="m.setting"),
            
            questionary.Separator("----------------------------------------------------"),
            questionary.Choice("❌ THOÁT HỆ THỐNG", value="exit")
        ],
        style=custom_style,
        instruction="(Use the arrow keys (↑ ↓) on your keyboard to scroll, and press Enter to select.)"
    ).ask()
    
    return lua_chon
def cst():
    console = Console()
    user_temp = os.environ.get('TEMP')
    # 2. Thư mục Temp của hệ thống Windows
    system_temp = r'C:\Windows\Temp'
    
    folders_to_clean = [user_temp, system_temp]
    deleted_files_count = 0
    deleted_size = 0  

    with Progress() as progress:
        task = progress.add_task("[cyan]Cleaning junk files...", total=len(folders_to_clean))

        for folder in folders_to_clean:
            if not folder or not os.path.exists(folder):
                progress.advance(task)
                continue
                
            # Duyệt qua các tệp tin trong thư mục
            for root, dirs, files in os.walk(folder):
                for file in files:
                    if file.endswith(('.tmp', '.log')):
                        file_path = os.path.join(root, file)
                        try:
                            # Lấy dung lượng trước khi xóa
                            deleted_size += os.path.getsize(file_path)
                            os.remove(file_path)
                            deleted_files_count += 1
                        except Exception:
                            continue
            
            progress.advance(task)

    mb_saved = deleted_size / (1024 * 1024)
    s = (
        f"CLEAN TEMP SUCCESSFUL \n\n"
        f"Files deleted: {deleted_files_count}\n"
        f"Space recovered: {mb_saved:.2f} MB\n"
    )
    
    print(s)

def c_debug(file_path):
    console = Console()
    
    if not os.path.exists(file_path):
        console.print(f"[bold red]Error:[/] File '{file_path}' not found!")
        return

    ext = os.path.splitext(file_path)[1].lower()
    cmd = []
    language = ""

    if ext == ".py":
        cmd = ["python", file_path]
        language = "python"
    elif ext == ".cpp":
        # Yêu cầu máy có cài g++ (MinGW)
        executable = file_path.replace(".cpp", ".exe")
        compile_cmd = ["g++", file_path, "-o", executable]
        console.print("[yellow]Compiling C++...[/]")
        result = subprocess.run(compile_cmd, capture_output=True, text=True)
        if result.returncode != 0:
            console.print(Panel(result.stderr, title="Compilation Error", border_style="red"))
            return
        cmd = [executable]
        language = "cpp"
    elif ext == ".cs":
        # Yêu cầu máy có cài .NET SDK (csc)
        executable = file_path.replace(".cs", ".exe")
        compile_cmd = ["csc", "/out:" + executable, file_path]
        console.print("[yellow]Compiling C#...[/]")
        result = subprocess.run(compile_cmd, capture_output=True, text=True)
        if result.returncode != 0:
            console.print(Panel(result.stderr, title="Compilation Error", border_style="red"))
            return
        cmd = [executable]
        language = "csharp"
    else:
        console.print("[red]Unsupported file type![/]")
        return
    console.print(Panel(f"Debugging: [bold cyan]{file_path}[/]", border_style="white"))
    
    try:
        process = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        
        if process.returncode == 0:
            console.print("[bold green]Execution Successful![/]")
            console.print(Panel(process.stdout, title="Output", border_style="green"))
        else:
            console.print("[bold red]Execution Failed (Runtime Error):[/]")
            syntax = Syntax(process.stderr, language, theme="monokai", line_numbers=True)
            console.print(Panel(syntax, title="Debug Traceback", border_style="red"))
            
    except subprocess.TimeoutExpired:
        console.print("[bold red]Error:[/] Execution timed out (Possible infinite loop).")
    except Exception as e:
        console.print(f"[bold red]Unexpected Error:[/] {str(e)}")\


BOARD_WIDTH = 10
BOARD_HEIGHT = 20

# Khai báo 7 hình khối chuẩn của Tetris (Tetrominoes)
SHAPES = [
    [[1, 1, 1, 1]],                             # Khối I
    [[1, 0, 0], [1, 1, 1]],                     # Khối J
    [[0, 0, 1], [1, 1, 1]],                     # Khối L
    [[1, 1], [1, 1]],                           # Khối O (Vuông)
    [[0, 1, 1], [1, 1, 0]],                     # Khối S
    [[0, 1, 0], [1, 1, 1]],                     # Khối T
    [[1, 1, 0], [0, 1, 1]]                      # Khối Z
]

class Tetris:
    def __init__(self):
        """Khởi tạo trạng thái ban đầu của game."""
        # Khởi tạo bảng game 20x10, toàn bộ là số 0 (ô trống)
        self.board = [[0] * BOARD_WIDTH for _ in range(BOARD_HEIGHT)]
        self.score = 0
        self.game_over = False
        
        self.current_piece = None
        self.piece_x = 0
        self.piece_y = 0
        
        # Tạo khối gạch đầu tiên
        self.new_piece()

    def new_piece(self):
        """Tạo một khối gạch mới rơi xuống từ trên cùng."""
        self.current_piece = random.choice(SHAPES)
        # Đặt khối gạch ở giữa viền trên cùng
        self.piece_x = BOARD_WIDTH // 2 - len(self.current_piece[0]) // 2
        self.piece_y = 0
        
        # Nếu vừa tạo ra đã va chạm -> Game Over
        if self.check_collision(self.current_piece, self.piece_x, self.piece_y):
            self.game_over = True

    def check_collision(self, piece, offset_x, offset_y):
        """
        Kiểm tra va chạm. Trả về True nếu va chạm tường, đáy hoặc khối gạch khác.
        - piece: Ma trận của khối gạch cần kiểm tra.
        - offset_x, offset_y: Tọa độ dự kiến của khối gạch.
        """
        for y, row in enumerate(piece):
            for x, cell in enumerate(row):
                if cell: # Chỉ kiểm tra các ô có giá trị 1 của khối gạch
                    board_x = offset_x + x
                    board_y = offset_y + y
                    
                    # 1. Chạm đáy
                    if board_y >= BOARD_HEIGHT:
                        return True
                    # 2. Chạm 2 bên tường
                    if board_x < 0 or board_x >= BOARD_WIDTH:
                        return True
                    # 3. Chạm gạch cũ (chỉ kiểm tra khi gạch đã vào trong bảng)
                    if board_y >= 0 and self.board[board_y][board_x]:
                        return True
        return False

    def rotate_piece(self):
        """Xoay khối gạch 90 độ theo chiều kim đồng hồ."""
        # Kỹ thuật xoay ma trận 2D trong Python: zip(*piece[::-1])
        rotated = [list(row) for row in zip(*self.current_piece[::-1])]
        
        # Chỉ áp dụng xoay nếu khối mới xoay không bị va chạm
        if not self.check_collision(rotated, self.piece_x, self.piece_y):
            self.current_piece = rotated

    def move(self, dx, dy):
        """Di chuyển khối gạch theo tọa độ dx, dy. Trả về True nếu di chuyển thành công."""
        if not self.check_collision(self.current_piece, self.piece_x + dx, self.piece_y + dy):
            self.piece_x += dx
            self.piece_y += dy
            return True
        return False

    def hard_drop(self):
        """Tính năng thả khối gạch rơi thẳng xuống đáy ngay lập tức."""
        while self.move(0, 1):
            pass
        self.lock_piece()

    def lock_piece(self):
        """Gắn cứng khối gạch hiện tại vào bảng game khi nó chạm đáy/chạm gạch khác."""
        for y, row in enumerate(self.current_piece):
            for x, cell in enumerate(row):
                if cell:
                    self.board[self.piece_y + y][self.piece_x + x] = 1
                    
        # Kiểm tra và xóa hàng, sau đó sinh khối mới
        self.clear_lines()
        self.new_piece()

    def clear_lines(self):
        """Kiểm tra hàng nào đã xếp đầy, xóa nó và dồn các hàng trên xuống."""
        lines_to_clear =[]
        for i in range(BOARD_HEIGHT):
            if all(self.board[i]): # Nếu tất cả các ô trong hàng đều là 1
                lines_to_clear.append(i)
                
        if not lines_to_clear:
            return

        # Xóa các hàng đã đầy
        for i in lines_to_clear:
            del self.board[i]
            # Thêm hàng trống mới vào trên cùng
            self.board.insert(0, [0] * BOARD_WIDTH)
            
        # Tính điểm (Càng xóa nhiều hàng 1 lúc điểm càng cao)
        cleared = len(lines_to_clear)
        if cleared == 1: self.score += 100
        elif cleared == 2: self.score += 300
        elif cleared == 3: self.score += 500
        elif cleared >= 4: self.score += 800

    def draw(self):
        """Vẽ bảng game lên Terminal. Dùng kỹ thuật cộng chuỗi để chống nháy màn hình."""
        # Tạo một bản sao tạm thời của bảng để vẽ khối gạch đang rơi lên đó
        display_board = [row[:] for row in self.board]
        
        # Vẽ khối gạch đang rơi vào bảng tạm
        for y, row in enumerate(self.current_piece):
            for x, cell in enumerate(row):
                if cell and self.piece_y + y >= 0:
                    display_board[self.piece_y + y][self.piece_x + x] = 2 # 2 là gạch đang rơi

        # Xây dựng toàn bộ giao diện thành 1 chuỗi (Double Buffering)
        output = "\n"
        output += "╔" + "══" * BOARD_WIDTH + "╗\n"
        for row in display_board:
            output += "║"
            for cell in row:
                if cell == 0:
                    output += " ." # Ô trống
                elif cell == 1:
                    output += "[]" # Gạch đã rơi
                elif cell == 2:
                    output += "██" # Gạch đang rơi
            output += "║\n"
        output += "╚" + "══" * BOARD_WIDTH + "╝\n"
        
        output += f" ĐIỂM SỐ: {self.score}\n"
        output += " ĐIỀU KHIỂN: \n"
        output += " [A]/[D] hoặc [<-]/[->]: Di chuyển\n"
        output += " [W] hoặc [^]         : Xoay khối\n"
        output += " [S] hoặc [v]         : Rơi nhanh hơn\n"
        output += " [Space]              : Hard Drop (rơi chạm đáy)\n"
        output += " [Q]                  : Thoát game\n"

        # Xóa màn hình và in toàn bộ ra trong 1 lần
        os.system('cls' if os.name == 'nt' else 'clear')
        print(output)

# ================= HÀM XỬ LÝ NHẬP LIỆU =================
def get_input():
    """Bắt phím người dùng không gián đoạn (Non-blocking)."""
    if msvcrt.kbhit():
        key = msvcrt.getch()
        
        if key in[b'\xe0', b'\x00']:
            key = msvcrt.getch()
            if key == b'K': return 'LEFT'
            elif key == b'M': return 'RIGHT'
            elif key == b'H': return 'UP'
            elif key == b'P': return 'DOWN'
        else:
            try:
                char = key.decode('utf-8').lower()
                if char == 'a': return 'LEFT'
                if char == 'd': return 'RIGHT'
                if char == 'w': return 'UP'
                if char == 's': return 'DOWN'
                if char == ' ': return 'SPACE'
                if char == 'q': return 'QUIT'
            except:
                pass
    return None

def tr():
    game = Tetris()
    
    last_drop_time = time.time()
    drop_interval = 0.5 
    
    game.draw()
    
    while not game.game_over:
        # 1. Bắt phím điều khiển
        action = get_input()
        
        if action == 'QUIT':
            break
        elif action == 'LEFT':
            game.move(-1, 0)
            game.draw()
        elif action == 'RIGHT':
            game.move(1, 0)
            game.draw()
        elif action == 'UP':
            game.rotate_piece()
            game.draw()
        elif action == 'DOWN':
            # Soft drop: Giúp gạch rơi xuống 1 ô ngay lập tức
            if game.move(0, 1):
                last_drop_time = time.time()
            game.draw()
        elif action == 'SPACE':
            game.hard_drop()
            last_drop_time = time.time()
            game.draw()
        current_time = time.time()
        if current_time - last_drop_time > drop_interval:
            if not game.move(0, 1):
                game.lock_piece()
            
            last_drop_time = current_time
            game.draw()
        time.sleep(0.01)

    # Khi vòng lặp kết thúc (Game Over)
    os.system('cls' if os.name == 'nt' else 'clear')
    game.draw()
    print("\n" + "="*30)
    print("      GAME OVER!      ")
    print(f"Tổng điểm của bạn: {game.score}")
    print("="*30)
    print("PRESS ANY KEY TO EXIT...")
    
    while msvcrt.kbhit(): msvcrt.getch()
    msvcrt.getch()            




























   










































# Các lệnh hệ thống của Novec
COMMANDS_LIST = ['info', 'ptk', 'nedt', 'cd', 'history', 'cls', 'exit', 'm.1', 'm.2', 'm.3', 'm.4',
                'm.5', 'm.6', 'm.7', 'm.8', 'm.9', 'm.10', 'm.11', 'm.12', 'm.13', 'm.14', 'm.15',
                'm.16', 'm.17', 'm.18', 'm.19', 'm.20', 'm.21', 'm.22', 'm.23', 'm.24', 'm.25', 'm.26', 'm.27',
                'm.28', 'm.29', 'novex', 'cl 1', 'cl 2', 'cl 3', 'cl 4', 'cl 5', 'cl 6', 'cl 7', 'cl 8',
                'fl', 'tree', 'nedt', 'conv.', 'write', 'cd ..', 'pip', 'winver', 'ping', 'cls', 'setting', 'cl',
                'ps', 'play:', 'run.python',  'pwd', 'mkdir', 'rm', 'run', 'serch', 'rename', 'kill', 'read', 'nvec.e',
                'realtime', 'matrixrain', 'count]>', 'set', 'count]', 'conv.ascii', 'do.cmd]', 'help', 'restart'
                 ] 
def lcml(text, COMMAND_LIST):
    from colorama import Fore, Style
    import os
    
    if not text:
        return ""

    parts = text.split(' ')
    colored_result = []

    for i, part in enumerate(parts):
        if i == 0:
            # Xử lý màu cho Lệnh chính
            cmd = part.lower()
            if cmd in COMMAND_LIST:
                colored_result.append(Fore.GREEN + part + Fore.WHITE)
            elif cmd == "":
                colored_result.append("")
            else:
                # Nếu có tham số phía sau mà lệnh đầu sai -> Đỏ, nếu đang gõ -> Trắng
                color = Fore.RED if len(parts) > 1 else Fore.WHITE
                colored_result.append(color + part + Fore.WHITE)
        else:
            # Xử lý màu cho Tham số hoặc Đường dẫn
            if part.startswith('-') or part.startswith('/'):
                colored_result.append(Fore.CYAN + part + Fore.WHITE)
            elif os.path.exists(part):
                colored_result.append(Fore.YELLOW + part + Fore.WHITE)
            else:
                colored_result.append(Fore.WHITE + part)

    return " ".join(colored_result) + Style.RESET_ALL
def smart_python_runner(file_path):
    if not os.path.exists(file_path):
        print(f"{Fore.RED}[!] Error: File '{file_path}' not found.{Fore.RESET}")
        return

    print(f"{Fore.BLUE}🚀 Novec is executing: {Fore.WHITE}{file_path}")
    print(f"{Fore.DIM}{'='*40}{Fore.RESET}")

    try:
        # Khởi chạy file Python như một tiến trình con
        process = subprocess.Popen(
            ['python', file_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            universal_newlines=True
        )

        # Hàm đọc output theo thời gian thực (Real-time Stream)
        def stream_output(pipe, color):
            for line in iter(pipe.readline, ''):
                print(f"{color}{line.strip()}{Fore.RESET}")
            pipe.close()

        # Dùng Thread để stdout và stderr không chặn lẫn nhau
        out_thread = threading.Thread(target=stream_output, args=(process.stdout, Fore.WHITE))
        err_thread = threading.Thread(target=stream_output, args=(process.stderr, Fore.RED))

        out_thread.start()
        err_thread.start()

        out_thread.join()
        err_thread.join()

        return_code = process.wait()
        
        if return_code == 0:
            print(f"{Fore.DIM}{'='*40}{Fore.RESET}")
            print(f"{Fore.GREEN}✔ Execution successful.{Fore.RESET}")
        else:
            print(f"{Fore.RED}✘ Execution failed with exit code {return_code}.{Fore.RESET}")

    except Exception as e:
        print(f"{Fore.RED}[!] System Error: {str(e)}{Fore.RESET}")




def starting_novec():
    check_boot_password()
    current_user = login_system()
    play_startup_sound("a\\Untitled332.wav")
    temple_intro()
    time.sleep(2)
    startup_sequence(current_user)


    # --- 3. HIỆU ỨNG BOOT HỆ THỐNG ---
    os.system('cls' if os.name == 'nt' else 'clear')
    force_focus_and_f11()
    print( Fore.BLUE + f"... WELCOME TO NOVEC CLI v{ver}")
    print( Fore.BLUE + f"... LOGGED IN AS: {current_user.upper()}")
    loading_bar('Starting Novec-CLI', 442, 1.8, bar_size=50)
    os.system('cls' if os.name == 'nt' else 'clear')

    print("\n")
    menu()
    cmboot(f"... THE SYSTEM IS READY | WELCOME, {get_novec_greeting(current_user)} {current_user.upper()}!", mau_xanh_neon, mau_xanh_petek)
    cmboot(f"NOVEC CLI version {ver} {now2} {g}...(64 bit) run on {os_name} {os_version}", mau_xanh_neon, mau_xanh_petek)
    cmboot(f"Type 'help', 'uti', 'menu', 'menu3' for more information.! | (c) 2026 Nguyễn Lý Nam Việt. All rights reserved", mau_xanh_neon, mau_xanh_petek)
    console.print("[italic dim]  💡 Tip: Press [bold red]CTRL + C[/] at any time to emergency exit the program.[/]", justify="left")
    whiteboot_animation(f"CPU LOAD  : {cpu_usage}%", 0.007)
    whiteboot_animation(f"RAM USAGE : {ram.percent}% ({round(ram.used/1073741824, 1)}GB/total)", 0.007)
    whiteboot_animation(f"STORAGE   : {round(disk.free/1073741824, 1)}GB available", 0.007)
    whiteboot_animation(f"UPTIME    : {uptime} hours", 0.007)
    print("\n")
    novec_line()
    print("\n"*2)  


if __name__ == "__main__":
    current_user = starting_novec()

novecx_vars = {}
novecx_lists = {}
novecx_tuples = {}
user_variables = {}


line_counter = 0 
while True:
    try:
        utils = NovecUtils()
        p_color = themes[current_theme]["prompt"]
        t_color = themes[current_theme]["text"]
        current_path = os.getcwd()
        prompt_text = Fore.CYAN + f"{current_path}> " + Fore.WHITE         
        raw_input = input(prompt_text).strip()
        cmd = raw_input.lower() 
        if not raw_input:
            continue


        
        if cmd == "menu3":
            lua_chon = menu3()       
            if lua_chon is None or lua_chon == "exit":
                print(Fore.YELLOW + "Menu3 is Close.")
                continue 
            cmd = lua_chon    
        if cmd != "history":
            novec_history.append(raw_input)
        if cmd == "ptk":
            ptk()
        elif cmd.lower().startswith("cd "):
            path_target = cmd[3:].strip()
            try:
                os.chdir(path_target)
            except FileNotFoundError:
                print(Fore.RED + f"Error[367]: Folder not found '{path_target}'")

        elif cmd == "m.14" or cmd == "nedt":
            if __name__ == "__main__":
                mainnvc()
                input("press ENTER to exit...")   
        elif cmd.lower() == "cd ..":
            os.chdir("..")
            
        elif cmd.lower().startswith("bin.e:"):
            raw_payload = cmd[6:].strip()
            print(Style.DIM + " [SYSTEM] Initializing Binary Stream Encoding...")
                    
            try:
                encoded_result = " ".join(format(ord(char), '08b') for char in raw_payload)
                
                print(Fore.CYAN + " [BINARY] : " + Fore.WHITE + encoded_result + "\n")
            except Exception as e:
                print(Fore.RED + f" [CRITICAL ERROR] Encoding failed: {e}\n")
        elif cmd.lower().startswith("bin.d:"):
            binary_payload = cmd[6:].strip()
            print(Style.DIM + " [SYSTEM] Decrypting Binary Stream Protocol...")
                    
            try:
                binary_units = binary_payload.split(" ")
                decoded_result = "".join(chr(int(unit, 2)) for unit in binary_units)
                
                print(Fore.GREEN + " [DECODED TEXT] : " + Fore.WHITE + decoded_result + "\n")
            except Exception:
                # Error message in English for invalid binary
                print(Fore.RED + " [!] ERROR: Invalid Binary Format. Use 8-bit units (0/1) separated by spaces.\n")
        elif cmd.startswith("py "):
            # Thực thi code Python nhanh (Quick Eval)
            code = raw_input[3:].strip()
            try:
                print(f"{Fore.YELLOW}>>> Result:{Fore.RESET}")
                exec(code)
            except Exception as e:
                print(f"{Fore.RED}Runtime Error: {e}{Fore.RESET}")                
        elif cmd.startswith("kill "):
            target = cmd.split(" ")[1] 
            result = kill_process(target)
            console.print(result)

            
        # Command: tree [directory]
        elif cmd.startswith("tree"):
            from rich.tree import Tree
            from rich.console import Console
            import os

            console = Console()
            parts = raw_input.split()
            path = parts[1] if len(parts) > 1 else "."

            if os.path.exists(path):
                tree = Tree(f"[bold cyan] {os.path.abspath(path)} [/bold cyan]")
                
                # Hàm đệ quy để xây dựng các nhánh
                def build_tree(current_path, tree_node):
                    try:
                        # Lấy danh sách file và thư mục, sắp xếp thư mục lên trước
                        for item in sorted(os.listdir(current_path)):
                            item_path = os.path.join(current_path, item)
                            
                            if os.path.isdir(item_path):
                                branch = tree_node.add(f"[cyan]📁 {item}[/cyan]")
                                build_tree(item_path, branch)
                            else:
                                # Nhánh file (Màu White)
                                tree_node.add(f"[white]📄 {item}[/white]")
                    except PermissionError:
                        tree_node.add("[red] [!] Access Denied[/red]")
                build_tree(path, tree)
                console.print(tree)
                console.print(f"\n[cyan][✓] Tree structure completed.[/cyan]")
            else:
                print(Fore.RED + f" [!] Error: Path '{path}' not found.")

        # 7. LỆNH TRUY XUẤT TUPLE: gettup>index (tuple_or_var)
        elif cmd.startswith("gettup>"):
            try:
                # Bước 1: Tách lấy chỉ số (index) từ lệnh gettup>
                # Ví dụ: gettup>1 -> lấy số 1
                header_end = cmd.find(" ")
                if header_end == -1:
                    # Nếu không có dấu cách, lấy từ sau dấu '>' đến hết
                    index_str = cmd[7:].strip()
                else:
                    index_str = cmd[7:header_end].strip()
                
                idx = int(index_str)
                
                # Bước 2: Tách lấy phần nội dung nằm trong ngoặc (...) hoặc tên biến
                start_paren = cmd.find("(")
                end_paren = cmd.rfind(")")
                
                target_data = None
                
                # TH1: Người dùng nhập trực tiếp tuple: gettup>1 ("a", "b")
                if start_paren != -1 and end_paren != -1:
                    raw_content = cmd[start_paren + 1 : end_paren].strip()
                    # Tách các phần tử và làm sạch
                    target_data = [item.strip().strip('"').strip("'") for item in raw_content.split(",") if item.strip()]
                
                # TH2: Người dùng dùng biến đã lưu: gettup>1 a
                else:
                    var_name = cmd[header_end:].strip()
                    if var_name in novecx_tuples:
                        target_data = novecx_tuples[var_name]
                    else:
                        print(f"{Fore.RED}Error: Tuple '{var_name}' not found.{Fore.RESET}")
                        continue

                # Bước 3: Kiểm tra và xuất kết quả (White & Cyan)
                if target_data is not None:
                    if 0 <= idx < len(target_data):
                        result = target_data[idx]
                        print(f"{Fore.CYAN}>> {Fore.WHITE}{result}{Fore.RESET}")
                    else:
                        print(f"{Fore.RED}Error: Index {idx} out of range (Length: {len(target_data)}).{Fore.RESET}")

            except Exception as e:
                print(f"{Fore.RED}Error[192]: gettup execution failed. {e}{Fore.RESET}")        
        elif cmd.startswith("tup:"):
            try:
                eq_idx = cmd.find("=")
                var_name = cmd[4:eq_idx].strip()
                right_side = cmd[eq_idx + 1:].strip()

                # --- TRƯỜNG HỢP 1: Chuyển từ List l: sang Tuple ---
                # Cú pháp: tup:b = tup(l:a)
                if right_side.startswith("tup(l:") and right_side.endswith(")"):
                    # Tách lấy tên list nguồn
                    source_list_name = right_side[6:-1].strip()
                    
                    if source_list_name in novecx_lists:
                        # Lấy dữ liệu từ RAM của list
                        list_data = novecx_lists[source_list_name]
                        
                        # Chuyển đổi thủ công (Cày dòng code ở đây)
                        temp_elements = []
                        for element in list_data:
                            temp_elements.append(element)
                        
                        # Lưu vào RAM của tuple
                        novecx_tuples[var_name] = tuple(temp_elements)
                        
                        # Hiển thị kết quả: Màu Cyan và White
                        print(f"{Fore.CYAN}>> {Fore.WHITE}{novecx_tuples[var_name]}{Fore.RESET}")
                    else:
                        print(f"{Fore.RED}Error: List 'l:{source_list_name}' not found.{Fore.RESET}")

                elif "(" in right_side and ")" in right_side:
                    content_raw = right_side[right_side.find("(")+1 : right_side.rfind(")")].strip()
                    elements = [item.strip().strip('"').strip("'") for item in content_raw.split(",") if item.strip()]
                    novecx_tuples[var_name] = tuple(elements)
                    print(f"{Fore.CYAN}>> {Fore.WHITE}{novecx_tuples[var_name]}{Fore.RESET}")

            except Exception as e:
                print(f"{Fore.RED}Error[192]: Tuple conversion failed. {e}{Fore.RESET}")
        elif cmd.startswith("search "):
            parts = raw_input.split(" ")
            if len(parts) >= 3:
                # Get keyword (remove quotes) and filename
                keyword = parts[1].replace('"', '').strip()
                filename = parts[2].strip()
                
                if os.path.exists(filename):
                    print(Fore.CYAN + f"\n[ Searching for '{keyword}' in {filename}... ]")
                    found_count = 0
                    
                    try:
                        with open(filename, 'r', encoding='utf-8') as f:
                            # Read all lines into a list
                            lines = f.readlines()
                            for line_number, line_content in enumerate(lines, 1):
                                # Check if keyword exists in the line (case-insensitive)
                                if keyword.lower() in line_content.lower():
                                    print(Fore.YELLOW + f"Line {line_number:03d} | " + Fore.WHITE + line_content.strip())
                                    found_count += 1
                        
                        if found_count > 0:
                            print(Fore.GREEN + f"\n[✓] Search complete. Found {found_count} match(es).")
                        else:
                            print(Fore.RED + "\n[!] No matches found.")
                    except Exception as e:
                        print(Fore.RED + f"[!] Error reading file: {e}")
                else:
                    print(Fore.RED + f"[!] Error: File '{filename}' not found.")
            else:
                print(Fore.YELLOW + "Usage: search \"keyword\" [filename]")
                print("Example: search \"login\" main.py")
        elif cmd.startswith("count]:"):
            duration = raw_input[7:].strip()
            
            if duration:
                start_countdown(duration)
            else:
                print(f"{Fore.RED}[!] Usage: count]: 10sec / 5min / 1hour{Fore.WHITE}")        
        elif cmd.startswith("taskkill"):
            parts = cmd.split()
    
            if len(parts) < 2:
                print("Sử dụng: taskkill [/f] [tên_ứng_dụng hoặc PID]")
            else:
        # Kiểm tra xem có tham số /f không
                is_force = "/f" in parts
        
        # Lấy mục tiêu (là phần tử cuối cùng trong câu lệnh)
                target = parts[-1]
        
                if target == "/f": # Trường hợp người dùng gõ mỗi 'taskkill /f'
                    print("[ERROR] Thiếu tên ứng dụng hoặc PID để kill!")
                else:
                    result = novec_taskkill(target, force=is_force)
                    console.print(result)
        # 4. LỆNH KHỞI TẠO LIST: l:name = [val1, val2, ...]
        elif cmd.startswith("l:"):
            try:
                # Bước 1: Tách tên list và nội dung bên trong ngoặc []
                # Ví dụ: l:a = [1, 2+3] -> var_part: "a", list_content: "1, 2+3"
                split_idx = cmd.find("=")
                var_name = cmd[2:split_idx].strip()
                list_raw = cmd[cmd.find("[") + 1 : cmd.rfind("]")].strip()
                
                # Bước 2: Tách các phần tử bằng dấu phẩy
                elements_raw = list_raw.split(",")
                processed_list = []
                
                # Bước 3: Duyệt từng phần tử để tính toán (Đây là chỗ cày dòng code!)
                for item in elements_raw:
                    item = item.strip()
                    if not item: continue
                    
                    # Thử tính toán nếu phần tử là một biểu thức (5+4, 7*4)
                    try:
                        # Thay thế các biến số v: vào biểu thức trước khi tính
                        for v_n, v_v in novecx_vars.items():
                            if v_n in item:
                                item = item.replace(v_n, str(v_v))
                                
                        # Tính toán giá trị phần tử
                        val = eval(item.replace('^', '**'))
                        processed_list.append(val)
                    except:
                        # Nếu không tính được thì coi như đó là chuỗi
                        processed_list.append(item.replace('"', ''))
                
                # Lưu vào bộ nhớ list
                novecx_lists[var_name] = processed_list
                print(f"{Fore.CYAN}>> {Fore.WHITE}{processed_list}{Fore.RESET}")
                
            except Exception as e:
                print(f"{Fore.RED}Error[192]: List initialization failed. {e}{Fore.RESET}")
        elif cmd.startswith("getl>"):
            try:
                first_space = cmd.find(" ")
                if first_space == -1:
                    idx_part = cmd[5:].strip()
                else:
                    idx_part = cmd[5:first_space].strip()
                
                # Chuyển đổi chỉ số sang số nguyên
                index_val = int(idx_part)

                # --- BƯỚC 2: XÁC ĐỊNH ĐỐI TƯỢNG LIST ---
                target_list = None
                start_bracket = cmd.find("[")
                end_bracket = cmd.rfind("]")
                if start_bracket != -1 and end_bracket != -1:
                    raw_data = cmd[start_bracket + 1 : end_bracket].strip()
                    target_list = [item.strip().strip('"').strip("'") for item in raw_data.split(",") if item.strip()]
                else:
                    var_name = cmd[first_space:].strip()
                    if var_name in novecx_lists:
                        target_list = novecx_lists[var_name]
                    else:
                        print(f"{Fore.RED}Error: List 'l:{var_name}' not found.{Fore.RESET}")
                        continue
                if target_list is not None:
                    # Kiểm tra xem index có nằm trong phạm vi của list không
                    list_len = len(target_list)
                    if 0 <= index_val < list_len:
                        result_item = target_list[index_val]
                        # In kết quả chuẩn màu Việt yêu cầu
                        print(f"{Fore.CYAN}>> {Fore.WHITE}{result_item}{Fore.RESET}")
                    else:
                        print(f"{Fore.RED}Error: Index {index_val} out of range (Size: {list_len}).{Fore.RESET}")

            except ValueError:
                print(f"{Fore.RED}Error: Index must be a valid integer.{Fore.RESET}")
            except Exception as e:
                print(f"{Fore.RED}Error[192]: getl execution failed. {e}{Fore.RESET}")        
        elif cmd.startswith("bol "):
            try:
                expr = cmd[4:].strip()
                if "=" in expr and "==" not in expr and "!=" not in expr and ">=" not in expr and "<=" not in expr:
                    expr = expr.replace("=", "==")
                
                temp_expr = expr
                temp_expr = temp_expr.replace("True", "1")
                temp_expr = temp_expr.replace("False", "0")
                
                for v_n, v_v in novecx_vars.items():
                    if v_n in temp_expr:
                        temp_expr = temp_expr.replace(v_n, str(v_v))
                result = eval(temp_expr.replace('^', '**'))
                if isinstance(result, bool):
                    color_status = Fore.CYAN if result else Fore.RED
                    print(f"{color_status}{result}{Fore.RESET}")
                else:
                    print(f"{Fore.CYAN}>> {Fore.WHITE}{result}{Fore.RESET}")

            except Exception as e:
                print(f"{Fore.RED}Error[192]: Boolean logic error. {e}{Fore.RESET}")        
        elif cmd.startswith("nvec.zip "):
            # Extract path after the command
            target = raw_input[8:].strip()
            
            if target:
                print(f"[!] Processing compression for: {target}")
                result = compress_file_novec(target)
                
                if "Success" in result:
                    print(f"{Fore.GREEN} [OK] {result}{Fore.WHITE}")
                else:
                    print(f"{Fore.RED} [FAILED] {result}{Fore.WHITE}")
            else:
                print(f"{Fore.RED} [!] Usage: nvec.zip <file_path>{Fore.WHITE}")           
        elif cmd.startswith("conv.morse "):
            text = cmd.replace("conv.morse ", "").strip()
            result = utils.encode_morse(text)
            print(Fore.GREEN + f" [MORSE ENCODE]: {Fore.WHITE}{result}")

        elif cmd.startswith("unconv.morse "):
            code = cmd.replace("unconv.morse ", "").strip()
            result = utils.decode_morse(code)
            print(Fore.GREEN + f" [MORSE DECODE]: {Fore.WHITE}{result}")

        # --- LỆNH BINARY ---
        elif cmd.startswith("conv.bin "):
            text = cmd.replace("conv.bin ", "").strip()
            result = utils.text_to_binary(text)
            print(Fore.GREEN + f" [BINARY ENCODE]: {Fore.WHITE}{result}")

        elif cmd.startswith("unconv.bin "):
            binary = cmd.replace("unconv.bin ", "").strip()
            result = utils.binary_to_text(binary)
            print(Fore.GREEN + f" [BINARY DECODE]: {Fore.WHITE}{result}")
        elif cmd.lower().startswith("run "):
            file_name = cmd[4:].strip()
            if os.path.exists(file_name):
                if file_name.endswith(".py"):
                
                    subprocess.run(["python", file_name])
                else:
              
                    os.startfile(file_name)
            else:
                print(Fore.RED + f"Error[367]: File '{file_name}' không tồn tại.")
        # 1. LỆNH IN: write(...)
        elif cmd.startswith("write.from("):
                try:
                    content = cmd[cmd.find("(") + 1 : cmd.rfind(")")].strip()
                    if "to" in content:
                        s_part, e_part = content.lower().split("to")
                        start, end = int(s_part.strip()), int(e_part.strip())
                        step = 1 if start <= end else -1
                        for i in range(start, end + step, step):
                            print(f"{Fore.WHITE}{i}")
                    else:
                        print(f"{Fore.RED}[Error]: Use write.from(1to10)")
                except:
                    print(f"{Fore.RED}[Error]: Invalid range in write.from")
                continue

        elif cmd.startswith("write("):
            try:
                    # Tách nội dung trong ngoặc
                raw_content = cmd[cmd.find("(") + 1 : cmd.rfind(")")].strip()
                output = ""

                    # --- Xử lý Triple Quotes """ ---
                if raw_content.startswith('"""') and raw_content.endswith('"""'):
                    output = raw_content[3:-3]
                
                    # --- Xử lý Nhân bản chuỗi (*) ---
                elif "*" in raw_content:
                    parts = raw_content.split("*")
                    text_part = parts[0].strip().strip('"').strip("'")
                    multiplier = parts[1].strip()
                    # Kiểm tra xem text_part có phải là biến không
                    val = text_part
                    if text_part in novecx_vars: val = novecx_vars[text_part]
                    
                    if multiplier == "inf":
                        print(f"{Fore.YELLOW}Press Ctrl+C to stop...{Fore.RESET}")
                        try:
                            while True:
                                print(f"{Fore.WHITE}{val}")
                        except KeyboardInterrupt:
                            print(f"\n{Fore.CYAN}[Novecx]: Loop stopped.")
                        continue
                    else:
                        output = str(val) * int(multiplier)
                
                    # -- Xử lý Biến hoặc Chuỗi thường ---
                else:
                        # Kiểm tra xem nội dung có nằm trong dấu ngoặc kép không
                    if (raw_content.startswith('"') and raw_content.endswith('"')) or \
                       (raw_content.startswith("'") and raw_content.endswith("'")):
                            output = raw_content[1:-1]
                    else:
                        # Nếu không có ngoặc kép, kiểm tra xem có phải biến không
                        if raw_content in novecx_vars:
                            output = novecx_vars[raw_content]
                        elif raw_content in novecx_lists:
                            output = novecx_lists[raw_content]
                        else:
                            # Nếu không phải biến, coi như chuỗi thô
                            output = raw_content
                if output is not None:
                    final_result = str(output).replace('\\n', '\n').replace('\\t', '\t')
                    print(f"{Fore.WHITE}{final_result}")

            except Exception as e:
                print(f"{Fore.RED}[NOVECX Error]: write() syntax error.")
            continue
        elif cmd.startswith("v:") or cmd.startswith("vs:"):
            try:
                # Tìm vị trí dấu bằng để tách tên biến và giá trị
                split_idx = cmd.find("=")
                var_info = cmd[:split_idx].strip()
                var_name = var_info[var_info.find(":") + 1:]
                
                raw_val = cmd[split_idx + 1:].strip()
                if cmd.startswith("vs:"):
                    novecx_vars[var_name] = raw_val.replace('"', '')
                else:
                    novecx_vars[var_name] = eval(raw_val.replace('^', '**'))
            except:
                print(f"{Fore.RED}Error: Assignment failed.{Fore.RESET}")
        elif cmd.startswith("do "):
            try:
                expr = cmd[3:].strip()
                for v_n, v_v in novecx_vars.items():
                    if v_n in expr:
                        expr = expr.replace(v_n, str(v_v))
                
                # Tính toán kết quả
                calculation = eval(expr.replace('^', '**'))
                print(f"{Fore.CYAN}>> {Fore.WHITE}{calculation}{Fore.RESET}")
            except:
                print(f"{Fore.RED}Error: Calculation could not be performed.{Fore.RESET}")
        elif cmd.startswith("count]"):
            try:
                direction = cmd[6] 
                raw_data = cmd[8:-1]
                items = [eval(x.replace('^', '**').strip()) for x in raw_data.split(',')]
                items.sort(reverse=(direction == '<'))
                
                digit_count = sum(len(str(abs(x)).replace('.', '')) for x in items)
                
                print(f">> {digit_count} (Asnwer: {items})\n")
            except Exception as e:
                print(f" [!] syntax error Count: {e}\n")
        elif cmd.startswith("run.python "):
            file_target = raw_input[11:].strip() 
            
            if not file_target:
                print(Fore.YELLOW + "Usage: run.python [filename.py]")
                print("Example: run.python main.py")
            else:
                if os.path.exists(file_target):
                    if file_target.endswith(".py"):
                        # --- UX: Execution Header ---
                        print(Fore.CYAN + f"\n[ NOVEC EXECUTION ENGINE ]")
                        print(Fore.WHITE + f"» Running: {file_target}")
                        print(Fore.BLUE + "─" * 45) 
                        
                        try:
                            # Execute Python script
                            subprocess.run(["python", file_target])
                        except Exception as e:
                            print(Fore.RED + f"\n[!] Runtime Error: {e}")
                        print(Fore.BLUE + "─" * 45)
                        print(Fore.GREEN + f"[✓] Process '{file_target}' finished.\n")
                    else:
                        print(Fore.RED + f"[!] Error: '{file_target}' is not a valid Python file (.py)")
                else:
                    print(Fore.RED + f"[!] Error: File '{file_target}' not found in current directory.")
        elif cmd.startswith("theme "):
            theme_name = cmd.split(" ", 1)[1].strip()
            if theme_name in themes:
                current_theme = theme_name
                os.system('cls' if os.name == 'nt' else 'clear') 
                print(p_color + f"Theme switched to: {theme_name.upper()}")
            else:
                print(Fore.RED + f"Unknown theme! Available: {', '.join(themes.keys())}")
            

        elif cmd == "python" or cmd.startswith("python "):
                try:
                    if cmd == "python":
                        print(Fore.CYAN + "[*] Starting Python Interpreter... Type 'exit()' to return to NOVEC.")
                        subprocess.run(["python"])
                    else:
                        py_args = raw_input.split()
                        subprocess.run(py_args)
                except FileNotFoundError:
                    print(Fore.RED + "Error[367]: Python is not installed or not in PATH.") 

        elif cmd.startswith("nvec.e:"):
            content = raw_input[6:].strip()
            if content:
                encoded_result = nvec_encode_advanced(content)
                print(Fore.CYAN + f"\n [nvec-E ENCODED]: " + Fore.WHITE + encoded_result + "\n")
            else:
                print(Fore.RED + " [!] Error: No content to encode.")            
        elif cmd.startswith("print"):
            content = cmd[5:].strip()
            
            if not content:
                print("")
                continue
            start_char = content[0]
            end_char = content[-1]
            
            if (start_char == "[" and end_char == "]") or (start_char == "(" and end_char == ")"):
                # Trích xuất phần lõi bên trong ngoặc
                inner = content[1:-1].strip()
                result = safe_eval(inner, utils)
                
                # Hiển thị kết quả
                if "Error" in str(result):
                    print(Fore.RED + str(result))
                else:
                    print(Fore.WHITE + f"{result}")
            else:
                print(Fore.WHITE + content)
            
          
        elif cmd == "history":
            print(Fore.CYAN + "\n--- HISTORY LIST---")
            if not novec_history:
                print(Fore.WHITE + "(Empty)")
            else:
                for i, h in enumerate(novec_history, 1):
                    print(Fore.YELLOW + f"{i:02d} | " + Fore.WHITE + h)
            print(Fore.CYAN + "--------------------------\n")
                
        elif cmd.startswith("rename "):
                old_name = raw_input[7:].strip()
                
                if os.path.exists(old_name):
                    # Hiện prompt hỏi tên mới
                    new_name = input(Fore.CYAN + f"Enter new name for '{old_name}': ").strip()
                    
                    if new_name:
                        try:
                            os.rename(old_name, new_name)
                            print(Fore.GREEN + f"[✓] Renamed to '{new_name}'")
                        except Exception as e:
                            print(Fore.RED + f"Error[192]: {e}")
                    else:
                        print(Fore.CYAN + "Operation cancelled.")
                else:
                    print(Fore.RED + f"Error: File '{old_name}' does not exist.")
        elif cmd.startswith("unset "):
            var_to_delete = raw_input[6:].strip()
            if var_to_delete in novec_env_vars:
                del novec_env_vars[var_to_delete]
                print(f"{Fore.CYAN}[SYSTEM] Variable '{var_to_delete}' removed.{Fore.WHITE}")
            else:
                print(f"{Fore.RED}[!] Error: Variable not found.{Fore.WHITE}")
        # Command: read [filename]
        elif cmd.startswith("read "):
            filename = raw_input[5:].strip()
            
            if not filename:
                print(Fore.YELLOW + "Usage: read [filename.txt/docx/py]")
                continue
                
            if os.path.isfile(filename):
                # --- UX: File Header ---
                print(Fore.BLUE + "═"*50)
                print(Fore.WHITE + f" READING: {filename.upper()}")
                print(Fore.BLUE + "═"*50)
                
                try:
                    if filename.lower().endswith(".docx"):
                        from docx import Document
                        doc = Document(filename)
                        for para in doc.paragraphs:
                            if para.text.strip():
                                print(Fore.WHITE + f" {para.text}")
                    
                    # Case 2: Python Scripts (With Preview & Run option)
                    elif filename.lower().endswith(".py"):
                        with open(filename, "r", encoding="utf-8") as f:
                            lines = f.readlines()
                            for i, line in enumerate(lines, 1):
                                print(Fore.YELLOW + f"{i:03d} | " + Fore.WHITE + line.rstrip())
                        
                        print(Fore.BLUE + "─" * 50)
                        confirm = input(Fore.MAGENTA + " >> Execute this script? (y/n): ").lower().strip()
                        if confirm == 'y':
                            print(Fore.CYAN + f" 🚀 Launching {filename}...")
                            import subprocess
                            subprocess.run(['python', filename])
                    
                    # Case 3: Plain Text / Source Code
                    else:
                        with open(filename, "r", encoding="utf-8") as f:
                            lines = f.readlines()
                            for i, line in enumerate(lines, 1):
                                # Line numbers for better readability
                                print(Fore.YELLOW + f"{i:03d} | " + Fore.WHITE + line.rstrip())


                except Exception as e:
                    print(Fore.RED + f" [!] ERROR[192]: Could not read file. {e}")
            else:
                print(Fore.RED + f" [!] Error: File '{filename}' not found.")            
        elif cmd.startswith("pip "):
            pip_command = raw_input.strip() 
            print(Fore.CYAN + "\n[ NOVEC PACKAGE MANAGER ]")
            print(Fore.WHITE + f"» Task: {pip_command}")

            loading_bar("ANALYZING DEPENDENCIES", 20, 0.5) 
    
            try:
                process = subprocess.run(pip_command, shell=True, capture_output=False, text=True)

                if process.returncode == 0:
                    print(Fore.GREEN + "\n" + "═"*30)
                    print(Fore.GREEN + "[✓] SUCCESS: Package operation completed.")
                    print(Fore.GREEN + "═"*30 + "\n")
                else:
                    print(Fore.RED + "\n" + "═"*30)
                    print(Fore.RED + f"[!] FAILED: Pip exited with code {process.returncode}")
                    print(Fore.YELLOW + "Tip: Check your internet connection or library name.")
                    print(Fore.RED + "═"*30 + "\n")

            except Exception as e:
                print(Fore.RED + f"\n[!] SYSTEM CRITICAL ERROR: {e}")
                   
        elif cmd.startswith("excel "):
            # Tách lấy tên file nằm sau chữ "excel "
            file_to_open = cmd.split(" ", 1)[1].strip()
            
            if os.path.exists(file_to_open):
                # Mở file và đọc dữ liệu
                with open(file_to_open, 'r', encoding='utf-8') as f:
                    try:
                        data = json.load(f)
                        # Ghép tất cả các ô thành 1 hàng duy nhất cách nhau bởi dấu |
                        output = " | ".join([f"{k}: {v}" for k, v in data.items()])
                        
                        print(Fore.CYAN + f"\n[ Nội dung file {file_to_open} ]")
                        print(Fore.WHITE + output + "\n")
                    except json.JSONDecodeError[367]:
                        print(Fore.RED + "\n[!] Error[113]:This file was not created by NOVEC SPREADSHEET.")
            else:
                print(Fore.RED + f"\n[!] The system could not find the file. '{file_to_open}'.")

        
        elif cmd.startswith("del "):
            target = raw_input[4:].strip()
            
            if not target:
                print(Fore.YELLOW + "Sử dụng: del [tên_file hoặc tên_thư_mục]")
            else:
                if os.path.exists(target):
                    # --- UX: Cảnh báo trước khi xóa ---
                    print(Fore.RED + f" [!] CẢNH BÁO: Bạn có chắc chắn muốn xóa '{target}'?")
                    confirm = input(Fore.YELLOW + " >> Nhấn 'y' để xác nhận, phím bất kỳ để hủy: ").lower().strip()
                    
                    if confirm == 'y':
                        try:
                            if os.path.isfile(target):
                                os.remove(target) # Xóa file
                                print(Fore.GREEN + f" [✓] Đã xóa file: {target}")
                            elif os.path.isdir(target):
                                # Kiểm tra nếu thư mục rỗng thì xóa, nếu không rỗng thì báo lỗi (an toàn)
                                try:
                                    os.rmdir(target) 
                                    print(Fore.GREEN + f" [✓] Đã xóa thư mục rỗng: {target}")
                                except OSError:
                                    print(Fore.RED + f" [!] Lỗi: Thư mục '{target}' không rỗng. Không thể xóa bằng lệnh del.")
                        except Exception as e:
                            print(Fore.RED + f" [!] Lỗi hệ thống khi xóa: {e}")
                    else:
                        print(Fore.CYAN + " [SYSTEM] Đã hủy lệnh xóa.")
                else:
                    print(Fore.RED + f" [!] Lỗi: Không tìm thấy '{target}' trong thư mục hiện tại.")

        elif cmd.startswith("info "):
            target = raw_input[5:].strip()
            
            if os.path.exists(target):
                import datetime, stat, ctypes
                from colorama import Fore, Style

                stats = os.stat(target)
                is_file = os.path.isfile(target)

                # 1. TẠO ASCII ART (Lưu thành list các dòng)
                if is_file:
                    color_art = Fore.WHITE
                    ascii_lines = [
                        " EEEEEEEEEE      ",
                        " EEEEEEEEEEEE    ",
                        " EEEEEEEEEEEEE   ",
                        " EEEEEEEEEEEEEE  ",
                        " EEEEEEEEEEEEEE  ",
                        " EEEEEEEEEEEEEE  ",
                        " EEEEEEEEEEEEEE  ",
                        " EEEEEEEEEEEEEE  ",
                        " EEEEEEEEEEEEEE  "
                    ]
                else:
                    color_art = Fore.YELLOW
                    ascii_lines = [
                        " EEEEE                ",
                        " ===================  ",
                        " EEEEEEEEEEEEEEEEEEE  ",
                        " EEEEEEEEEEEEEEEEEEE  ",
                        " EEEEEEEEEEEEEEEEEEE  ",
                        " EEEEEEEEEEEEEEEEEEE  ",
                        " EEEEEEEEEEEEEEEEEEE  "
                        
                    
                    ]

                # 2. CHUẨN BỊ THÔNG SỐ (Tiếng Anh)
                def get_size(b):
                    for unit in ['B', 'KB', 'MB', 'GB']:
                        if b < 1024: return f"{b:.2f} {unit}"
                        b /= 1024
                    return f"{b:.2f} TB"

                ctime = datetime.datetime.fromtimestamp(stats.st_ctime).strftime('%Y-%m-%d %H:%M:%S')
                mtime = datetime.datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                
                # Check ReadOnly & Hidden
                mode = stats.st_mode
                is_readonly = not bool(mode & stat.S_IWRITE)
                try:
                    attrs = ctypes.windll.kernel32.GetFileAttributesW(target)
                    is_hidden = attrs & 2 
                except:
                    is_hidden = target.startswith('.')

                # Tạo danh sách các dòng thông tin (Sử dụng Magenta cho Label)
                L = Fore.MAGENTA + Style.BRIGHT # Label style
                V = Fore.WHITE + Style.NORMAL   # Value style
                
                info_lines = [
                    f"{L}Name     : {V}{os.path.basename(target).upper()}",
                    f"{L}Type     : {V}{'FILE' if is_file else 'DIRECTORY'}",
                    f"{L}Size     : {V}{get_size(stats.st_size)}",
                    f"{L}Created  : {V}{ctime}",
                    f"{L}Modified : {V}{mtime}",
                    f"{L}ReadOnly : {V}{'YES' if is_readonly else 'NO'}",
                    f"{L}Hidden   : {V}{'YES' if is_hidden else 'NO'}"
                ]

                # 3. IN SIDE-BY-SIDE (GHÉP DÒNG)
                print("") # Dòng trống cho thoáng
                # Lấy số dòng lớn nhất giữa ASCII và Info
                max_rows = max(len(ascii_lines), len(info_lines))
                
                for i in range(max_rows):
                    # Lấy dòng ASCII (nếu hết thì in khoảng trống)
                    left_part = (color_art + ascii_lines[i]) if i < len(ascii_lines) else " " * 15
                    # Lấy dòng Info (nếu hết thì in khoảng trống)
                    right_part = info_lines[i] if i < len(info_lines) else ""
                    
                    # In kết hợp
                    print(f" {left_part}   {right_part}")
                
                print(Fore.GREEN + f"\n [✓] Metadata fetch complete for: {target}\n" + Fore.RESET)
            else:
                print(Fore.RED + f" [!] ERROR: Path '{target}' not found." + Fore.RESET)     




        elif cmd.startswith("conv.ascii "):
            try:
                args = raw_input[11:].strip().split()
                
                if len(args) == 0:
                    print(Fore.RED + "Usage: conv.ascii <path> [width]")
                    continue
                
                img_path = args[0]
                width_choice = int(args[1]) if len(args) > 1 else 100
                if width_choice > 200:
                    width_choice = 200
                    print(Fore.WHITE + "[!] Width limited to 200 for stability.")

                print(Fore.CYAN + f"[SYSTEM] Converting {img_path} with width {width_choice}...")
                
                result = image_to_ascii(img_path, width_choice)
                
                if "Error" in result:
                    print(Fore.RED + result)
                else:
                    print(Fore.WHITE + result)
                    print(Fore.CYAN + f"[✓] ASCII Rendered at size: {width_choice}")
            
            except ValueError:
                print(Fore.WHITE + "Error: Width must be a number.")
            except Exception as e:
                print(Fore.WHITE + f"Error: {e}")


        elif cmd.startswith("cp-exe: "):
            target_path = cmd.replace("cp-exe: ", "").strip().strip('"')
            novec_compiler_engine(target_path)
        elif cmd.startswith("conv.nvec"):
            try:
                # Lấy tên file sau lệnh 'convert '
                target = cmd.split(" ", 1)[1].strip()
                
                # Khởi tạo bộ dịch nếu chưa có
                translator = NovecTranslator()
                translator.convert_file_to_nvec(target)
                
            except IndexError:
                print(Fore.YELLOW + " [!] Usage: convert <filename.txt>")
        elif cmd.startswith("vault"):
            try:
                args = cmd.split(" ")
                action = args[1]
                target_file = args[2]
                pwd = args[3]

                quantum_vault_engine(target_file, pwd, mode=action)
            except IndexError:
                print(Fore.YELLOW + " [!] Usage: vault <encrypt/decrypt> <file> <password>")
        elif cmd.startswith("unconv.nvec "):
            try:
                # Trích xuất đường dẫn file sau lệnh "unconv.nvec "
                target_path = cmd.split(" ", 1)[1].strip()
                
                # Khởi tạo và thực thi
                translator = NovecTranslator()
                translator.convert_nvec_to_txt(target_path)
                
            except IndexError:
                print(Fore.RED + " [X] Syntax Error: Please specify a file.")
                print(Fore.WHITE + " Usage: unconv.nvec secret_data.txt.nvec")
        # --- MUSIC PLAYER COMMANDS ---
        elif cmd.startswith("play:"):
            music_file = raw_input[5:].strip()
            if music_file:
                result = play_music(music_file)
                if "Error" in result:
                    print(f"{Fore.WHITE}[FAILED] {result}{Fore.WHITE}")
                else:
                    print(f"{Fore.CYAN}[OK] {result}{Fore.WHITE}")
            else:
                print(f"{Fore.WHITE}[!] Usage: play: <filename.wav/mp3>{Fore.WHITE}")

        elif cmd.startswith("stop:"):
            result = stop_music()
            print(f"{Fore.WHITE}[SYSTEM] {result}{Fore.WHITE}")     

    
            if result:
                print(f"{Fore.GREEN}\n--- SCAN COMPLETED ---{Style.RESET_ALL}")
                print(result)
                print(f"{Fore.GREEN}----------------------{Style.RESET_ALL}")   

        elif cmd.startswith("clean"):
    # clean C:/Downloads
            parts = cmd.split(" ", 1)
    
            if len(parts) > 1:
                path_to_clean = parts[1]
                novec_organizer(path_to_clean)
            else:
                novec_organizer(".")                
        elif cmd == "set" or cmd.startswith("set "):
            content = raw_input[4:].strip()
            
            if "=" in content:
                key, value = content.split("=", 1)
                novec_env_vars[key.strip()] = value.strip()
                print(f"{Fore.GREEN}[SET] Variable '{key.strip()}' has been set to '{value.strip()}'.{Fore.WHITE}")
            
            elif not content:
                print(f"\n{Fore.CYAN}--- NOVEC ENVIRONMENT VARIABLES ---{Fore.WHITE}")
                for k, v in novec_env_vars.items():
                    print(f" {k} = {v}")
                print("")
            else:
                print(f"{Fore.RED}[!] Usage: set key=value or just 'set' to view all.{Fore.WHITE}")    
        elif cmd.startswith("rm "):
            try:
                filename = raw_input[3:].strip() 
                
                # Kiểm tra file có tồn tại không
                if os.path.exists(filename):
                    # Hiện cảnh báo màu đỏ để Việt chú ý
                    print(Fore.RED + f"[!] WARNING: Are you sure you want to delete it permanently? '{filename}'?")
                    confirm = input(Fore.RED + "Confirm (y/n): ").lower().strip()
                    
                    if confirm == 'y':
                        if os.path.isdir(filename):
                            # Nếu là thư mục thì dùng rmdir
                            os.rmdir(filename)
                        else:
                                    # Nếu là file thì dùng remove
                            os.remove(filename)
                        print(Fore.GREEN + f"[✓] Deleted successfully: {filename}")
                    else:
                                print(Fore.CYAN + "[i] Deletion order canceled.")
                else:
                    print(Fore.RED + f"[!] Error[113]: No file or folder named '{filename}'.")
            
            except Exception as e:
                print(Fore.WHITE + f"[!] Error[194]: {e}")
        elif cmd.startswith("text.count "):
            # Lấy nội dung sau lệnh
            text_to_count = raw_input[11:].strip()
            
            if not text_to_count:
                print(Fore.WHITE + "Usage: text.count <text or file path>")
                continue
            
            # Kiểm tra nếu là đường dẫn file
            if os.path.exists(text_to_count):
                with open(text_to_count, 'r', encoding='utf-8') as f:
                    content = f.read()
            else:
                content = text_to_count
            words = content.split()
            lines = content.splitlines()
            print(f"Characters (with spaces): {len(content)}")
            print(f"Characters (no spaces):   {len(content.replace(' ', ''))}")
            print(f"Words:                    {len(words)}")
            print(f"Lines:                    {len(lines)}")


        elif cmd.startswith("conv.hex "):
            text = raw_input[9:].strip()
            if not text:
                print(Fore.RED + "Usage: conv.hex <văn bản>")
                continue
            
            # encode() chuyển text sang bytes, hex() chuyển bytes sang chuỗi hệ 16
            hex_result = text.encode('utf-8').hex(' ')
            print(Fore.GREEN + f"HEX: {hex_result.upper()}")




        elif cmd.startswith("do.cmd]"):
            cmd_to_run = cmd.split("]", 1)[1].strip()
                
            if cmd_to_run:
                console.print(f"[bold yellow]Executing:[/] [cyan]{cmd_to_run}[/]")
                try:
                    result = subprocess.run(
                        cmd_to_run, 
                        shell=True, 
                        capture_output=True, 
                        text=True, 
                        encoding='cp437'
                    )

                    if result.stdout:
                        console.print(Panel(result.stdout, border_style="green", title="Output"))
                    if result.stderr:
                        console.print(Panel(result.stderr, border_style="red", title="Error"))
                        
                except Exception as e:
                    console.print(f"[bold red]System Error:[/] {e}")
            else:
                console.print("[red]ERROR: You was not enter cmd: 'do.cmd]'[/]")
            
            input("\nPress enter to continue...")    
        elif cmd.startswith("conv.text "):
            hex_input = raw_input[10:].strip().replace(" ", "")
            if not hex_input:
                print(Fore.RED + "Usage: conv.text <hex code>")
                continue
                
            try:
                # bytes.fromhex() chuyển chuỗi hex về bytes, sau đó decode sang lại text
                text_result = bytes.fromhex(hex_input).decode('utf-8')
                print(Fore.GREEN + f"TEXT: {text_result}")
            except ValueError:
                print(Fore.RED + "Error: Invalid Hexadecimal string.")
            except Exception as e:
                print(Fore.RED + f"Error: {e}")





        elif cmd.startswith("conv.nvec-2"):
            try:
                # Splitting the file path from the command
                parts = cmd.split(" ", 1)
                if len(parts) < 2:
                    print(f"{Fore.WHITE}[!] Please provide a file path. Usage: conv.nvec-2 <filename>{Fore.WHITE}")
                    continue
                
                filepath = parts[1].strip()

                # 1. Reading the source file
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()

                # 2. Encoding the content
                encoded_content = nvec_encode_advanced(content)

                # 3. Rename the output file to <original_name>.nvect
                # Example: a.txt -> a.txt.nvect
                output_path = filepath + ".nvect" 
                
                with open(output_path, "w", encoding="utf-8") as f:
                    f.write(encoded_content)

                print(f"{Fore.CYAN}[SUCCESS] Encryption complete!{Fore.WHITE}")
                print(f"Source file: {filepath}")
                print(f"Encrypted file: {output_path}") # Now it shows a.txt.nvect

            except FileNotFoundError:
                print(f"{Fore.WHITE}[ERROR] File not found: {filepath}{Fore.WHITE}")
            except Exception as e:
                print(f"{Fore.WHITE}[ERROR] System error: {e}{Fore.WHITE}")    
        elif cmd == "pwd":
            print(Fore.WHITE + f"Current Path: {os.getcwd()}")
                
        elif cmd == "ptk.info":
            menu2() 
            
        elif cmd == "systeminfo" or cmd == "neofetch":
            ssi = show_system_info() 
            cyanboot_animation(ssi)      
        

        elif cmd == "realtime" or cmd == "clock":
            big_clock()    
        elif cmd == "ps":
                # Hiện các ứng dụng/tiến trình đang chạy
            print(">>> Loading Process List...")
            subprocess.run("tasklist", shell=True)
        elif cmd == "m.3" or cmd == "glitch":
            play_novec_tale()
        elif cmd == "matrixrain" or cmd == "matrixscreen":
            play_matrix_rain_optimized()
        elif cmd == "netconf":
                # Xem toàn bộ cấu hình mạng chi tiết
            print(">>> Retrieving Network Configuration...")
            subprocess.run("ipconfig /all", shell=True)
        elif cmd == "settings":
                # Mở bảng điều khiển Control Panel
            print(">>> Opening Control Panel...")
            subprocess.Popen("control") 
                # Dùng Popen để không làm treo NOVEC khi đang mở Control Panel
        elif cmd == "m.17":
            news_stream()    
        elif cmd == "cleanup":
                # Mở trình dọn dẹp rác ổ đĩa của Windows (Disk Cleanup)
            print(">>> Launching Disk Cleanup Utility...")
            subprocess.Popen("cleanmgr")
            # --- KẾT HỢP VÀO MANUAL Ô LỚN ---
        elif cmd == "" or cmd == "maze":
            start_novec_maze()
        elif cmd == "m.2":
            toan_hoc()
        elif cmd == "winlg" or cmd == "win.nf":
            os.system('cls' if os.name == 'nt' else 'clear')
            winlg()
        elif cmd == "uti":
            uti()
        elif cmd == "m.27":
            mini_excel()
            
        elif cmd == "ver" or cmd == "version" or cmd == "novec version":
            print(Fore.BLUE + f" Novec-CLI version: {ver}")
            print(Fore.WHITE + " Kernel: Python 3.11.9 ")
            print(Fore.WHITE + " Developed by: Nguyễn Lý Nam Viet")
            print(Fore.WHITE + " Copyright © 2026 Nguyễn Lý Nam Việt. All rights reserved (Novec - CLI)")
            print(Fore.WHITE + " Copyright © Microsoft Corporation. All rights reserved (Windows CMD features)")
            print(Fore.WHITE + " © Google LLC. All rights reserved. (Integrated with Gemini AI and Google Search)")
        
        elif cmd == "nyan":
            nyan_cat_animation(duration=5) 
        elif cmd == "list" or cmd == "fl":
            files = os.listdir(".") # Lấy danh sách file ở thư mục hiện tại
            print(Fore.WHITE + f"\n--- FILE_LIST: {os.getcwd()} ---")
            for f in files:
        # Kiểm tra nếu là thư mục thì hiện màu khác, file hiện màu khác
                if os.path.isdir(f):
                    print(Fore.YELLOW + f"[FL] {f}")
                else:
                    print(Fore.WHITE + f"      {f}")
            print("\n")
        elif cmd == "bitcoin":
            crypto_tracker()    
        elif cmd == "m.28" or cmd == "nracer":
            start_novec_racer()

        elif cmd == "m.tc":
            menu_timer()     
        elif cmd == "winver":
                import subprocess

                # Lệnh này sẽ mở cửa sổ winver.exe của Windows
                subprocess.Popen("winver")
                print(Fore.GREEN + "[✓] Opening Windows Version Information...")      
        elif cmd == "m.25" or cmd == "google":
            
            google_gateway()
   
        elif cmd == "taskmgr":
                subprocess.Popen("taskmgr") # Mở Task Manager thật
        # Trong file novec_main_core.py, bên dưới các lệnh khác:
        elif cmd == "m.4":
            money()

        elif cmd == "sysinfo":
            print(">>> Gathering system hardware information...", color=Fore.CYAN)
            subprocess.run("systeminfo", shell=True) 
        elif cmd.startswith("ping "):
                target = raw_input.replace("ping ", "").strip()
                subprocess.run(f"ping {target}", shell=True)
        elif cmd == "syswatch":
            import psutil
            cpu = psutil.cpu_percent()
            ram = psutil.virtual_memory().percent
            
            # Vẽ thanh trạng thái đơn giản bằng ký tự [====>]
            def draw_bar(pct):
                bar_len = 20
                filled = int(bar_len * pct / 100)
                return "[" + "=" * filled + "-" * (bar_len - filled) + "]"

            print(Fore.CYAN + f"CPU Usage: {draw_bar(cpu)} {cpu}%")
            print(Fore.MAGENTA + f"RAM Usage: {draw_bar(ram)} {ram}%")        
        elif cmd == "myip":
                # Lệnh ipconfig nhưng lọc ra dòng chứa địa chỉ IP cho gọn
            subprocess.run("ipconfig | findstr IPv4", shell=True)        
        elif cmd == "m.26":
            play_radio_26()
        elif cmd == "netstat":
                loading_bar("SCANNING NETWORK PORTS", 24, 0.8, bar_size=25)
                subprocess.run("netstat -an", shell=True)


        elif cmd == "flame":
            lua()

        elif cmd == "getmac":
            print("Retrieving Physical Address (MAC)...", color=Fore.YELLOW)
            subprocess.run("getmac", shell=True)
        elif cmd == "calender" or cmd == "lich":
            novec_calendar()
        elif cmd == "m.29" or cmd == "gamehorse":
            novec_horse_racing()
            
        elif cmd == "error 999":
            show_fake_error_999()
            os.system('cls' if os.name == 'nt' else 'clear')
            show_novec_logo_26_15()
            menu()
            continue        
        elif cmd == "map":
            print(Fore.CYAN + " [!] Accessing Satellite Imagery via HTTPS...")
            # Sử dụng curl để lấy bản đồ từ một server khác (ví dụ: wttr.in/Moon hoặc v2.wttr.in)
            # Hoặc đơn giản là dùng curl tới một dịch vụ ASCII Map
            os.system("curl https://v2.wttr.in") 
            print(Fore.WHITE + "\n [TIP] This is a weather map. For a full world map, ensure Telnet is open.")
        elif cmd == "m.23":
            cmd1 = input(Fore.CYAN + "Enter the name of the file to read. (txt/docx/py): ").strip()
            if not cmd1:
                continue
                
            if os.path.isfile(cmd1):
                print("\n")
                try:
                    # Kiểm tra nếu là file Word
                    if cmd1.lower().endswith(".docx"):
                        from docx import Document
                        doc = Document(cmd1)
                        # Đọc từng đoạn văn bản trong file Word
                        for para in doc.paragraphs:
                            if para.text.strip(): # Chỉ in dòng có chữ
                                print(Fore.WHITE + para.text)
                    elif cmd1.lower().endswith(".py"):
                        ask = input(Fore.MAGENTA + "Do you want to launch this file? (y/n): ").lower().strip()
                        if ask == 'y':
                            print(Fore.CYAN + f"🚀 NOVEC is implementing {os.path.basename(cmd1)}...")
                            import subprocess
                            subprocess.run(['python', cmd1])
                            print(Fore.GREEN + "\n--- Complete implementing ---")
                    # Nếu là các file văn bản thông thường (txt, py, json...)
                    else:
                        with open(cmd1, "r", encoding="utf-8") as f:
                            lines = f.readlines()
                            print(Fore.WHITE + "--- SOURCE CODE CONTENT ---")
                            for i, line in enumerate(lines, 1):
                                # In số dòng màu vàng, nội dung màu trắng
                                print(Fore.YELLOW + f"{i:03d} | " + Fore.WHITE + line.rstrip())
                            
                    print(Fore.WHITE + "--------------------------\n")
                except Exception as e:
                    print(Fore.RED + f"Error[192] xử lý file: {e}")
            else:
                print(Fore.RED + f"File '{cmd1}' does not exist.")
            
        elif cmd == "pythonitt":
            pyifmt()
        # 4. Cài đặt hệ thống & Đổi màu nền (m.22)
        elif cmd == "m.22":
            print("|[1]: setup password  |")
            print("|[2]: background white|")
            print("|[3]: background black|")
            print("|[4]: system          |")
            setc = input("Select>>> ").strip()
            if setc == "1":
                login_system()
                menu()
            elif setc == "2":
                os.system('color F0')
                os.system('cls')
                # MẸO: strip=True sẽ loại bỏ tất cả Fore.COLOR khi in
                init(autoreset=True, strip=True) 
                is_light_mode = True
                print("Switched to Light Mode (All colors disabled).") 
                menu()
            elif setc == "4":
                cpu_usage = psutil.cpu_percent(interval=1)
                ram = psutil.virtual_memory()
                print(f"{Fore.CYAN}CPU Usage: {Fore.WHITE}{cpu_usage}%")
                print(f"{Fore.CYAN}RAM Usage: {Fore.WHITE}{ram.percent}%")  
                menu()  
            elif setc == "3":
                os.system('color 07')
                os.system('cls')
                # Bật lại màu sắc khi về nền đen
                init(autoreset=True, strip=False)
                is_light_mode = False
                print(Fore.GREEN + "Switched to Dark Mode (Colors enabled).")

            
    

        

        elif cmd == "time":
            print("Time:", time.strftime("%H:%M:%S"))
        elif cmd.startswith("debug"):
            parts = raw_input.split() 
            if len(parts) > 1:
                file_to_debug = parts[1]
                c_debug(file_to_debug) # Gọi hàm debug đã viết ở trên
            else:
                print(f"{Fore.RED}Error: Please specify a file! Usage: debug <filename>{Fore.WHITE}")   
        elif cmd == "novex":
            print(Fore.WHITE + " [ DOCUMENTATION: NOVEX PROGRAMMING LANGUAGE ]")
            print(Fore.CYAN + " " + "Status: Alpha Version 1.2.5")
            print(Fore.CYAN + " " + "Copyright 2026 by: Nguyen Ly Nam Viet. All Rights Reserved.")
            print("\n")

            # Section 1: Introduction
            print(Fore.CYAN + " 1. INTRO")
            print(Fore.WHITE + "    NOVEX is a scripting language currently under development.")
            print(Fore.WHITE + "    Focused on handling fundamental tasks on NOVEC CLI.")
            print(Fore.WHITE + "    Note: Syntax is strictly enforced and still in early stages.\n")

            # Section 2: Basic Commands
            print(Fore.CYAN + " 2. BASIC COMMANDS")
            print(Fore.WHITE + "    - Output       : write(\"content\")")
            print(Fore.WHITE + "    - Multi-Print  : write(\"abc\" * 3)")
            print(Fore.WHITE + "    - Infinite     : write(\"abc\" * inf) (Press Ctrl+C to stop)")
            print(Fore.WHITE + "    - Int Variable : v:a = 10")
            print(Fore.WHITE + "    - String Var   : vs:name = \"Viet\"")
            print(Fore.WHITE + "    - Calculation  : do (5 + 5) * 2 (Supports ^ for power)\n")

            # Section 3: Data Structures
            print(Fore.CYAN + " 3. DATA STRUCTURES")
            print(Fore.WHITE + "    - List         : l:a = [1, 2, 3]")
            print(Fore.WHITE + "    - Access List  : getl>index list_name")
            print(Fore.WHITE + "    - Tuple        : tup:t = (1, 2, 3)")
            print(Fore.WHITE + "    - Convert      : tup:b = tup(l:a)")
            print(Fore.WHITE + "    - Access Tuple : gettup>index tup_name\n")

            # Section 4: Logic
            print(Fore.CYAN + " 4. LOGIC & CONDITIONS")
            print(Fore.WHITE + "    - Boolean      : bol 5 > 3 (Returns True/False)")
            print(Fore.WHITE + "    - Operators    : =, !=, >, <, >=, <=\n")
        elif cmd == "cltemp":
            cst()
        elif cmd == "menu":
            os.system('cls' if os.name == 'nt' else 'clear')
            menu()
            cmboot(f"NOVEC CLI version {ver} {now2} {g}...(64 bit) run on {os_name} {os_version}", mau_xanh_neon, mau_xanh_petek)
            cmboot(f"Type 'help', 'uti', 'menu', 'menu3' for more information.! | (c) 2026 Nguyễn Lý Nam Việt. All rights reserved", mau_xanh_neon, mau_xanh_petek)
            console.print("[italic dim]  💡 Tip: Press [bold red]CTRL + C[/] at any time to emergency exit the program.[/]", justify="left")

        elif cmd == "m.10" or cmd == "millionare":
            play_millionaire()
        elif cmd == "weathercli" or cmd == "m.1":
            print(Fore.CYAN + " [!] Requesting satellite weather data from NOVEC Kernel...")

            os.system("curl -s wttr.in?0") 
            print(Fore.WHITE + "\n [INFO] Weather data source: wttr.in")
        elif cmd == "m.21":
            open_flip_master()
        elif cmd == "m.24" or cmd == "gemini":
            loading_bar('Starting GEMINI-CLI', 442, 1.8, bar_size=50)
            n_ai_gemini()

        elif cmd == 'm.19':
            winsound.Beep(2000, 50)
            novec_editor()
        elif cmd == "m.17":
            winsound.Beep(2000, 50)
            run_internal_app("calculator.exe")
        elif cmd == "clear":
            os.system("cls" if os.name == "nt" else "clear")
            menu()
        elif cmd == "system" or cmd == "m.7":
            winsound.Beep(2000, 50)
            print("System:", platform.platform())
        elif cmd == "m.health"or cmd == "m.6":
            c = input("chose[1]Eng, [2]:Vie.")
            if c == "1":
                novec_health_check()  
            else:
                novec_health_check_vi() 


        elif cmd == "takai1" or cmd == "m.31" or cmd == "takaigame" or cmd == "tk":
            takai1()            
        elif cmd == "novec.text" or cmd == "m.5":
            winsound.Beep(2000, 50)
            print(Fore.GREEN + "Starting NOVEC Text Editor...")
            open_text_editor()
        elif cmd.startswith("open "):
            url = cmd.replace("open ", "")
 
            if not url.startswith("http"):
                url = "https://" + url

            print("Opening:", url)
            webbrowser.open(url)
            

        elif cmd == "":
            continue
        elif cmd == "help" or cmd == "m.8":
            winsound.Beep(2000, 50)
            show_manual()
        elif cmd == "bren":
            bren()
        elif cmd == "m.trans":
            try:
                translate_engine()
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Program terminated by user.{Style.RESET_ALL}")      
        elif cmd == 'm.15':
            winsound.Beep(2000, 50)
            print("[1]. Level 1 (emoji)")
            print("[2]. Level 2 (math)")
            choice = input("Select Level: ")
            if choice == "1":
                winsound.Beep(2000, 50)
                start_memory_game(event=None)
            elif choice == "2":
                winsound.Beep(2000, 50)
                start_memory_math_game(event=None)
    
        elif cmd == "novec.update.game":
            github_raw_link = "https://raw.githubusercontent.com/TenCuaViet/Novec-Store/main/chase_game.py"
            novec_install_app(github_raw_link, "chase_game.py")
            

        elif cmd == "novec.chase" or cmd == "game..03" or cmd == "m.4":
            winsound.Beep(2000, 50)
            print(Fore.YELLOW + "🚀 LOADING [Survival Chase Engine]...")
            start_game()
        elif cmd == "restart":
            os.system('cls' if os.name == 'nt' else 'clear')
            starting_novec2()
        elif cmd == "m.13" or cmd == "nvec-1":    
            if __name__ == "__main__":
                init(autoreset=True)
                auto_register_nvec()

                vm = NovecTranslator()
                if len(sys.argv) > 1:
                    file_to_open = sys.argv[1]
                    if file_to_open.endswith(".nvec"):
                        vm.execute_nvec(file_to_open)
                        input(Fore.YELLOW + "\n[SYSTEM] Execution finished. Press Enter to exit...")
                else:
                    vm.launch_menu()
                    line_counter = 0

                    while True:
                        try:
                            user_input = input(Fore.CYAN + ">>> " + Fore.WHITE).strip()
                            if not user_input: continue
                            if user_input.lower() == 'exit': break

                            line_counter += 1
                            if user_input.upper().startswith("F-ENC:"):
                                vm.convert_file_to_nvec(user_input[6:].strip())
                            elif user_input.upper().startswith("F-SCR:"):
                                vm.convert_script_to_nvec(user_input[6:].strip())
                            elif user_input.upper().startswith("F-DEC:"):
                                vm.convert_nvec_to_txt(user_input[6:].strip())
                            elif user_input.startswith("v:") or user_input.startswith("vs:"):
                                split_idx = user_input.find("=")
                                if split_idx != -1:
                                    var_name = user_input[user_input.find(":") + 1 : split_idx].strip()
                                    raw_val = user_input[split_idx + 1:].strip()
                        
                                    if user_input.startswith("vs:"):
                                        vm.novecx_vars[var_name] = raw_val.replace('"', '').replace("'", "")
                                    else:
                                        expr = raw_val.replace('^', '**')
                                        for v_n, v_v in vm.novecx_vars.items():
                                            if v_n in expr: expr = expr.replace(v_n, str(v_v))
                                        vm.novecx_vars[var_name] = eval(expr)
                                    print(f"{Fore.GREEN}[Stored]{Fore.WHITE} {var_name}")
                            elif user_input.startswith("do "):
                                expr = user_input[3:].strip().replace('^', '**')
                                # Thay thế các biến đã lưu vào biểu thức
                                for v_n, v_v in vm.novecx_vars.items():
                                    if v_n in expr: expr = expr.replace(v_n, str(v_v))
                                calculation = eval(expr)
                                print(f"{Fore.CYAN}>> {Fore.WHITE}{calculation}")

                            # --- 4. LỆNH XUẤT VĂN BẢN (write) ---
                            elif user_input.startswith("write("):
                                # Lấy nội dung giữa ( )
                                raw_content = user_input[user_input.find("(") + 1 : user_input.rfind(")")].strip()

                                if raw_content.startswith('"""') and raw_content.endswith('"""'):
                                    final_out = raw_content[3:-3]
                                elif "*" in raw_content:
                                    parts = raw_content.split("*")
                                    text = parts[0].strip().strip('"').strip("'")
                                    mult = parts[1].strip()
                                    if mult == "inf":
                                        print(Fore.YELLOW + "Looping... (Ctrl+C to stop)")
                                        try:
                                            while True: print(text)
                                        except KeyboardInterrupt: print(Fore.CYAN + "\n[Novecx]: Stopped.")
                                        continue
                                    else:
                                        final_out = text * int(mult)
                                else:
                                    final_out = vm.novecx_vars.get(raw_content, raw_content.strip('"').strip("'"))
                    
                                print(Fore.WHITE + str(final_out).replace('\\n', '\n'))
                            elif user_input.startswith("count]"):
                                direction = user_input[6] # lấy ký tự > hoặc <
                                raw_data = user_input[user_input.find("[") + 1 : user_input.find("]")]
                                items = [eval(x.replace('^', '**').strip()) for x in raw_data.split(',')]
                                items.sort(reverse=(direction == '<'))
                                digit_count = sum(len(str(abs(x)).replace('.', '')) for x in items)
                                print(f"{Fore.CYAN}>> {Fore.WHITE}{digit_count} (Sorted: {items})")
                            elif user_input.upper().startswith("E:"):
                                print(vm.encode_text(user_input[2:].strip()))
                            elif user_input.upper().startswith("D:"):
                                print(vm.decode_text(user_input[2:].strip()))
                            else:
                                print(Fore.RED + f" [NOVEC Error[192]]: Unknown command '{user_input[:10]}...'")
                            if line_counter > 15:
                                line_counter = 0

                        except KeyboardInterrupt:
                            print(Fore.YELLOW + "\n [!] Interrupted. Type 'exit' to close.")
                        except Exception as e:
                            print(Fore.RED + f" [NOVECX Error[192]]: {e}")   
        elif cmd == 'tree.ascii':
            cay()
        elif cmd == "m.18":
            winsound.Beep(2000, 50)
            novec_weather_app()
        elif cmd == "calendar" or cmd == 'lich':
            novec_calendar()
        elif cmd == "aihoi":
            print("Ai Hỏi" * 10000)
        elif cmd == "novec.paint" or cmd == "m.6":
            winsound.Beep(2000, 50)
            print(Fore.CYAN + "🎨 Opening Novec Paint Studio...")
            novec_paint_app()
        elif cmd == "klmm" or cmd == "dino":
            klmm()
        elif cmd == 'qr':
            novec_qr_creator()    
        elif cmd == "ascii" or cmd == "helpascii":
            lblueboot_animation("rick.ascii")
            lblueboot_animation("nyan.ascii")
            lblueboot_animation("earth.ascii")
            lblueboot_animation("coin.ascii")    
            lblueboot_animation("tree.ascii") 
        elif cmd == "rick.ascii" or cmd == "cmd.rick":
            os.system('curl ascii.live/rick')
        elif cmd == "nyan.ascii" or cmd == "cmd.nyan":
            os.system('curl ascii.live/nyan')
        elif cmd == "earth.ascii" or cmd == "cmd.earth":
            os.system('curl ascii.live/earth')
        elif cmd == "coin.ascii" or cmd == "cmd.coin":
            os.system('curl ascii.live/coin')            
        elif cmd == "cl 0" or cmd == "cl re":
            os.system('color 0')
        elif cmd == "cl 1" or cmd == "cl a":
            os.system('color 1')
        elif cmd == "cl 2" or cmd == "cl b":
            os.system('color 2')
        elif cmd == "cl 3" or cmd == "cl c":
            os.system('color 3')
        elif cmd == "cl 4" or cmd == "cl d":
            os.system('color 4')
        elif cmd == "cl 5" or cmd == "cl e":
            os.system('color 5') 
        elif cmd == "cl 6" or cmd == "cl f":
            os.system('color 6') 
        elif cmd == "cl 7" or cmd == "cl g":
            os.system('color 7') 
        elif cmd == "cl 8" or cmd == "cl h":
            os.system('color 8')
        elif cmd == "cl 9" or cmd == "cl i":
            os.system('color 9')
        elif cmd == "cl s" or cmd == "color menu":
            print("""
    (Power by Python Colorama)
    cl 0/re = classic     cl 8/h = Gray
    cl 1/a  = Blue        cl 9/i = Light Blue
    cl 2/b  = Green       
    cl 3/c  = Aqua        
    cl 4/d  = Red         
    cl 5/e  = Purple      
    cl 6/f  = Yellow      
    cl 7/g  = White       
       
""")                               
        elif cmd == "credits":
            print("\n creator: Nguyen Ly Nam Viet")

        elif cmd == "dự báo" or cmd == "dubao" or cmd == "m.11":
            winsound.Beep(2000, 50)
            dubao() 
            
        
    
        elif cmd == "tetris" or cmd == "m.32":
            tr()
        elif cmd == "exit":
            print(Fore.YELLOW + "Turning off the NOVEC system... Restoring the screen for you.")
            play_startup_sound("a\\Untitled335.wav")
            os.system('cls' if os.name == 'nt' else 'clear')
            time.sleep(1)
            break
        elif cmd not in VALID_COMMANDS:
            suggestion = suggest_command(cmd)
            if suggestion:
                print(f"{Fore.YELLOW}[?] Do you want to use the command: '{suggestion}'? (y/n)")
                choice = msvcrt.getch().decode('utf-8').lower()
                if choice == 'y':
                 cmd = suggestion


                else:
                    print(Fore.RED + f"[X] Unknown command: {cmd}")
            else:
                print(Fore.RED + f"[X] Unknown command: {cmd}")




        elif "=" in raw_input and "==" not in raw_input:
            try:
                var, val_expr = raw_input.split("=", 1)
                var = var.strip()
                # Lưu vào môi trường env của NOVEC
                env[var] = eval(val_expr.strip(), {}, env)
                print(Fore.BLUE + f"Variable Saved: {var} = {env[var]}")
            except Exception as e:
                print(Fore.RED + f"Error[192] variable: {e}")
            continue
        
        # ---------------------------------------------------------
        # KHỐI C: CHỐT CHẶN CUỐI CÙNG (TÍNH TOÁN HOẶC BÁO Error[192])
        # ---------------------------------------------------------
        else:
            # Thử tính toán toán học (ví dụ gõ: 10 + 20 * 5)
            result = safe_eval(raw_input)
            if result is not None:
                if isinstance(result, bool):
                    print((Fore.GREEN if result else Fore.RED) + Style.BRIGHT + str(result))
                else:
                    print(Fore.YELLOW + f">> {result}")
            else:
                # Nếu không phải toán học, cũng không trùng lệnh nào ở trên
                print(Fore.RED + f"[NOVEC Error[192]]: Unknown command '{cmd}'")
        if line_counter > 5:
            print(Fore.CYAN + f"\n[!] Screen crowded: {line_counter} lines.")
            ask = input(Fore.WHITE + "Clear screen? (y/n): ").lower().strip()
            if ask == 'y':
                os.system('cls' if os.name == 'nt' else 'clear')
                show_novec_logo_26_15() 
                menu()
            line_counter = 0
    except KeyboardInterrupt:
        print(Fore.MAGENTA + "\n[!] ERROR [017]: Please type 'exit' to exit safely..")
    except Exception as e:
        print(Fore.RED + f"[NOVEC Critical Error[221]]: {e}")

print("\nCLOSING NOVEC...")
input("Press enter on your keyboard to exit Novec-CLI...")