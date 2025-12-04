import time, sys, os

class Colors:
    def __init__(self):
        self.colors_list = [
            '\033[91m', # Merah
            '\033[93m', # Kuning
            '\033[92m', # Hijau
            '\033[96m', # Cyan
            '\033[94m', # Biru
            '\033[95m', # Magenta
        ]
        self.ENDC = '\033[0m'
    
    def get_gradient_color(self, index, max_val):
        color_index = int((index / max_val) * len(self.colors_list)) % len(self.colors_list)
        return self.colors_list[color_index]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

TOTAL_WIDTH = 50
SPEED = 0.1
CYCLE_PAUSE = 1.0
COLORS = Colors()

try:
    clear_screen()
    while True:
        
        for offset in range(0, TOTAL_WIDTH // 2):
            
            left_spaces_1 = ' ' * offset
            wave_chars_1 = '█' * (TOTAL_WIDTH - 2 * offset)
            color_1 = COLORS.get_gradient_color(offset, TOTAL_WIDTH // 2)
            line_1 = f"{left_spaces_1}{color_1}{wave_chars_1}{COLORS.ENDC}"

            center_chars = 'O'
            left_wave_2 = '#' * offset
            right_wave_2 = '#' * (TOTAL_WIDTH // 2 - offset)
            color_2 = COLORS.get_gradient_color(offset + 2, TOTAL_WIDTH // 2)
            line_2 = f"{color_2}{left_wave_2}{center_chars}{right_wave_2}{COLORS.ENDC}"
            
            char_static = '-'
            color_3 = COLORS.get_gradient_color(offset + 4, TOTAL_WIDTH // 2)
            line_3 = f"{color_3}{char_static * TOTAL_WIDTH}{COLORS.ENDC}"

            output = f"{line_1}\n{line_2}\n{line_3}"
            
            sys.stdout.write(output + f"\033[{3}A" + '\r')
            sys.stdout.flush()
            time.sleep(SPEED)
        
        time.sleep(CYCLE_PAUSE)

        for offset in range(TOTAL_WIDTH // 2, -1, -1):
            
            left_spaces_1 = ' ' * offset
            wave_chars_1 = '█' * (TOTAL_WIDTH - 2 * offset)
            color_1 = COLORS.get_gradient_color(offset, TOTAL_WIDTH // 2)
            line_1 = f"{left_spaces_1}{color_1}{wave_chars_1}{COLORS.ENDC}"

            center_chars = 'O'
            left_wave_2 = '#' * offset
            right_wave_2 = '#' * (TOTAL_WIDTH // 2 - offset)
            color_2 = COLORS.get_gradient_color(offset + 2, TOTAL_WIDTH // 2)
            line_2 = f"{color_2}{left_wave_2}{center_chars}{right_wave_2}{COLORS.ENDC}"
            
            char_static = '='
            color_3 = COLORS.get_gradient_color(offset + 4, TOTAL_WIDTH // 2)
            line_3 = f"{color_3}{char_static * TOTAL_WIDTH}{COLORS.ENDC}"

            output = f"{line_1}\n{line_2}\n{line_3}"
            
            sys.stdout.write(output + f"\033[{3}A" + '\r')
            sys.stdout.flush()
            time.sleep(SPEED)

        time.sleep(CYCLE_PAUSE)

except KeyboardInterrupt:
    print("\n" * 3)
    print(COLORS.ENDC)
    sys.exit()