# ——————————————————— 🗂️ File Sorter
# ✅ Create dirs in main PATH
# ✅ Move the photos to the Images folder and the videos to the Videos folder
# ✅ Move the txt file to the TXT and the code to the Code folder
# ✅ Add a help mode (Help book)

# o Add function reset a last changes

# o Create folder with name Day and Month file, and move the file his

import os
import sys
from time import sleep
from time import ctime

if os.path.isfile('history_changes.log'):
	os.remove('history_changes.log')

print('\n—————————————— 🗂️ File Sorter\n')

path = '.' if len(sys.argv) < 2 else sys.argv[1] # Work PATH
mode = '-h' if len(sys.argv) < 3 else sys.argv[2] # Select mode

new_dirs = ['Dirs','Images', 'Videos', 'TXT', 'Code']

files = os.listdir(path)
os.chdir(path)

def dry_run(unsorted_files, path):
	display_text("simple output", os.path.abspath(path))

	for index, file in enumerate(unsorted_files):

		sleep(0.5)
		load_changes_to_log('.', file)

		if os.path.isdir(file) and os.listdir(file) != []:
			print(f"{index + 1}. {file} ———>", *os.listdir(file))
		else:
			print(f"{index + 1}. {file}")

def by_type(unsorted_files, path):

	display_text("TYPE FILE", path)

	files = sorted(unsorted_files, key=lambda file: os.path.splitext(file)[-1])
	
	images = ['.jpg', '.png', '.gif']
	videos = ['.mp4', '.webp']
	txt = ['.txt', '.docx']
	code = ['.py', '.html', '.css', '.js', '.sh', '.cpp', '.cs', '.php']

	os.makedirs('Images', exist_ok=True)
	os.makedirs('Videos', exist_ok=True)
	os.makedirs('TXT', exist_ok=True)
	os.makedirs('Code', exist_ok=True)
	os.makedirs('Dirs', exist_ok=True)

	for index, file in enumerate(files):
		sleep(0.5)
		print(f"{index + 1}. {file.ljust(len(max(unsorted_files, key=len)))} | {'Dir' if os.path.splitext(file)[1] == '' else os.path.splitext(file)[1]	}")

		if file not in new_dirs and file != sys.argv[0] and file != '.git':
			if os.path.splitext(file)[1] in images:
				load_changes_to_log('Images', file)
			elif os.path.splitext(file)[1] in videos:
				load_changes_to_log('Videos', file)
			elif os.path.splitext(file)[1] in txt:
				load_changes_to_log('TXT', file)
			elif os.path.splitext(file)[1] in code:
				load_changes_to_log('Code', file)
			elif os.path.splitext(file)[1] == '':
				load_changes_to_log('Dirs', file)

def by_date(unsorted_files):
	display_text("CREATION/CHANGED/MODIFICATION", path)

	def sum_hours(file):

		time = ctime(os.path.getmtime(file)).split()
		months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec',]

		# Translate the format time in minutes: Wed Sep 16 23:50:14 2026
		summ_minutes = (((int(time[4]) * 365) * 24) * 60) + ((((months.index(time[1]) + 1) * 30) * 24) * 60) + ((int(time[2]) * 24) * 60)
		minutes = [int(t) for t in time[3].split(':')]

		return summ_minutes + (minutes[0] * 60) + minutes[1]

	sort_files = sorted(unsorted_files, key=sum_hours)

	for index, file in enumerate(sort_files):
		sleep(0.5)
		load_changes_to_log('.', file)
		print(f"{index + 1}. {file.ljust(len(max(sort_files, key=len)))} | {ctime(os.path.getmtime(file))}")

def by_size(unsorted_files, path):
	display_text("SIZE", path)

	sort_files = sorted(unsorted_files, key=lambda file: os.path.getsize(file))

	for index, file in enumerate(sort_files):
		sleep(0.5)
		load_changes_to_log('.', file)
		print(f"{index + 1}. {file.ljust(len(max(sort_files, key=len)))} | {round(os.path.getsize(file) / 1024, 2)}KB")

def reset_last_changes(files, path):
	pass
	#
	#
	#   При первой сортировке/перемещении/удаление/изменений файлов
	#	Создаётся лог history_changes.log, и туда записываются действия над файлами
	# 	Если файл был перемещён: имя_файла: первый_путь_файла, второй_путь_файла, третий_путь_файла
	#	Если файл был удалён: имя_файла: удалён [дата:время]
	#	Если файл был изменён: имя_файла: последние изменения [дата:время]
	#	И при --reset-last-changes начинать с последнего пути, то есть возвращать его по последнему пути
	#   
	# 	НАПРИМЕР: фиксируем /home/slowburn/FS/'pavel_durov_edit.mp4' --> /home/slowburn/FS/'pavel_durov_edit.mp4'/Videos
	#	ЛОГ ЗАПИСИ: 'pavel_durov_edit.mp4': /home/slowburn/FS/'pavel_durov_edit.mp4', /home/slowburn/FS/'pavel_durov_edit.mp4'/Videos
	#   Иначе просто записывать в лог нынешний путь
	#
	#
	#

def display_text(filter_name, path):
	print(f'You select sorted filter by {filter_name} in {path}')
	sleep(0.5)
	print('One second...')

def help():
	print(f'Usage: python3 {sys.argv[0]} [FOLDER] [MODE]\n')
	print(f"  {str("-t, --by-type").ljust(20)} Distribute the files into folders (Images, Videos, TXT, Code, Dirs).")
	print(f"  {str("-h, --help").ljust(20)} Get a help book")

def load_changes_to_log(folder_name, file):
	with open('history_changes.log', 'a+') as file_path:

		folders = []

		if folder_name == '.':
			folders.append(os.path.abspath(file))
		else:
			folders.append(f"{os.path.abspath(file)}, ")
			os.replace(file, f'{folder_name}/{file}')
			folders.append(os.path.abspath(file))

		file_path.write(f"{str(file + ":").ljust(31)}")
		file_path.writelines(folders)
		file_path.write("\n")

modes = {
	'-h': help,
	'-t': by_type,
	'-r': dry_run,
	'-s': by_size,

	'--help': help,
	'--by-type': by_type,
	'--dry-run': dry_run,
	'--by-date': by_date,
	'--by-size': by_size,
	'--reset-last-changes': reset_last_changes,
}

if mode in ['-h', '--help']:
	modes[mode]()
else:
	modes[mode](files, path)
