# ——————————————————— 🗂️ File Sorter
# o Заменить подстрочную проверку file not in sys.argv[0] / file not in '.git' на сравнение путей
# o Обработать коллизию имён в by_type (единое поведение с -u и -d)
# o Обработать смену файловой системы при перемещении

# o Создавать папки Low/Medium/High/Hard Size:
# 	o Low Size < 25MB
# 	o Medium Size > 25MB
#	o High Size >= 50MB
# 	o Hard Size >= 500MB

import os
from datetime import datetime
from sys import argv
from time import sleep
from time import ctime

print('\n--------------- 🗂️ Сортировщик файлов')

path = '.' if len(argv) < 2 else argv[1] # Work PATH
mode = '-h' if len(argv) < 3 else argv[2] # Select mode

files = os.listdir(path)
os.chdir(path)

def dry_run(unsorted_files, path):
	display_text("simple output", os.path.abspath(path))

	for file in unsorted_files:
		print(f"|> {file}")

def by_type(unsorted_files, path):

	display_text("TYPE FILE", path)

	sort_files = sorted(unsorted_files, key=lambda file: os.path.splitext(file)[-1])
	txt = ['.txt', '.docx']
	code = ['.py', '.html', '.css', '.js', '.sh', '.cpp', '.cs', '.php']
	images = ['.jpg', '.png', '.gif']
	videos = ['.mp4', '.webp']

	os.makedirs('FS_TXT', exist_ok=True)
	os.makedirs('FS_Code', exist_ok=True)
	os.makedirs('FS_Images', exist_ok=True)
	os.makedirs('FS_Videos', exist_ok=True)
	os.makedirs('FS_Dirs', exist_ok=True)
	os.makedirs('FS_Other', exist_ok=True)

	files = {}

	for file in sort_files:
		print(f"{ file.ljust( len( max(unsorted_files, key=len)))} | Packing successfully ✓")

		if file not in ['FS_Dirs','FS_Images', 'FS_Videos', 'FS_TXT', 'FS_Code', 'FS_Other'] and file not in argv[0] and file not in '.git':

			abspath = os.path.abspath
			old_path = abspath(file)
			filename = os.path.split(old_path)[1]
			ext = os.path.splitext(file)[-1]

			if ext in images:
				os.rename(old_path, os.path.join(abspath('FS_Images'), file))
				files[filename] = old_path
				# ----------------------------------------------
			elif ext in videos:
				os.rename(old_path, os.path.join(abspath('FS_Videos'), file))
				files[filename] = old_path
				# ----------------------------------------------
			elif ext in txt:
				os.rename(old_path, os.path.join(abspath('FS_TXT'), file))
				files[filename] = old_path
				# ----------------------------------------------
			elif ext in code:
				os.rename(old_path, os.path.join(abspath('FS_Code'), file))
				files[filename] = old_path
				# ----------------------------------------------
			elif os.path.isdir(file):
				os.rename(old_path, os.path.join(abspath('FS_Dirs'), file))
				files[filename] = old_path
				# ----------------------------------------------
			else:
				os.rename(old_path, os.path.join(abspath('FS_Other'), file))
				files[filename] = old_path

	load_changes_to_log(files)

def by_date(unsorted_files, path):
	display_text("CREATION/CHANGED/MODIFICATION", path)

	def date_pars(file):
		time = ctime(os.path.getmtime(file)).split()
		months = ['', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec',]

		y, m, d = int(time[4]), months.index(time[1]), int(time[2])
		H, M, S = [int(i) for i in time[3].split(':')]

		date = datetime(y, m, d, H, M, S)

		return date

	sort_files = sorted(unsorted_files, key=date_pars)

	files = {}

	for file in sort_files:
		files[file] = os.path.abspath(file)
		print(f"|> {file.ljust(len(max(sort_files, key=len)))} | {ctime(os.path.getmtime(file))}")

		if file not in argv[0]:
			old_path_file = os.path.abspath(file)
			date = ctime(os.path.getmtime(file)).lstrip().split()
			foldername = f"FS_{date[-1]}_{date[1]}_{date[2]}"
				
			if foldername == os.path.split(old_path_file)[1]:
				continue
			else:
				if not os.path.isdir(foldername):
					os.mkdir(foldername)

				source = os.path.abspath(foldername)
				target = is_has_file(source, os.path.join(source, file), file, False)

				if not target:
					continue
				else:
					os.rename(old_path_file, target)

	load_changes_to_log(files)

def is_has_file(source, new_path_file, file, join_func=True):
	new_path_file = new_path_file if not join_func else os.path.join(new_path_file, file)

	if os.path.exists(new_path_file):
		print(f"\nФайл {file} уже существует в {new_path_file}")
		func_select = int(input("Выберите действие над ним, пропустить/заменить/переименовать (1, 2, 3): "))

		if func_select == 1:
			return False
		elif func_select == 2:
			return new_path_file
		elif func_select == 3:
			return os.path.join(source, input("Новое имя файла (с расширением): "))
	else:
		return new_path_file

def by_size(unsorted_files, path):
	display_text("SIZE", path)

	sort_files = sorted(unsorted_files, key=lambda file: os.path.getsize(file))

	files = {}

	for index, file in enumerate(sort_files):
		files[file] = os.path.abspath(file)
		print(f"{index + 1}. {file.ljust(len(max(sort_files, key=len)))} | {round(os.path.getsize(file) / 1024, 2)}KB")

	load_changes_to_log(files)

def unpack_and_clean(files, path):
	for filename in files:
		new_path = os.getcwd() # os.path.split(os.path.abspath(filename))[0] # Save the main path

		if filename in ['FS_Dirs', 'FS_Images', 'FS_Videos', 'FS_TXT', 'FS_Code', 'FS_Other'] + [date for date in files if '2026' in date and os.path.isdir(date)]:
			if not os.listdir(filename): # If folder is void
				os.rmdir(filename) # Delete void folder
				print(f"  ✗ Deleted {filename}")
				continue
			else: # Or Move to folder
				os.chdir(filename)
				print()
				for file in os.listdir():
					source = os.path.abspath(file)
					# target = os.path.join(new_path, file)
					target = is_has_file(source, new_path, file)

					# if os.path.exists(target):
					# 	print(f"Такой файл уже существует {file} в {target}")
					# 	func_select = int(input("Выберите действие над ним, пропустить/заменить/переименовать (1, 2, 3): "))
												# 	if func_select == 1:
					# 		continue
					# 	elif func_select == 2:
					# 		target = os.path.join(new_path, file)
					# 	elif func_select == 3:
					# 		# exsten_file = '.'.join([ext for ext in os.path.splitext(file)[1::]])
					# 		target = os.path.join(new_path, input("Новое имя файла (с расширением): "))
					# 		# file = file.split('.')
					# 		# file = ("FS_" + f"{file[0]}.{file[1]}")

					if not target:
						continue
					else:
						os.rename(source, target)
						print(f"  ↩ {file}: {source} → {target}")

				os.chdir("..") # After work with file, we come back

				if not os.listdir(filename):
					os.rmdir(filename) # Delete void folder
					print(f"  ✗ Deleted {filename}")

	print("\n✓ Unpacking successfully.")

def load_changes_to_log(files):
	if files:
		with open('history_changes.log', 'w') as log_file:
			padding = len(max(list(files.values()), key=len))

			for key, value in files.items():
				log_file.write(f"{key}: {value.rjust(padding)}\n")
	else:
		print('\n✓ Nothing changes.')

def display_text(filter_name, path):
	print(f'\nYou select sorted filter by {filter_name} in {path}\n')
	sleep(1)

def help():
	print(f'Usage: python3 {argv[0]} [FOLDER] [MODE]\n')
	print(f"  {str(" -h,  --help").ljust(25)} Get a help book.")
	print(f"  {str(" -r,  --dry-run").ljust(25)} Simple files output.")
	print(f"  {str(" -s,  --by-size").ljust(25)} File output and his size.")
	print(f"  {str(" -d,  --by-date").ljust(25)} File output and distribute the files into folders file creation/modification date.")
	print(f"  {str(" -u,  --unpack-files").ljust(25)} Unpacking files from folders (FS_Images, FS_Videos, FS_TXT, FS_Code, FS_Dirs, FS_Other).")
	print(f"  {str(" -t,  --by-type").ljust(25)} Distribute the files into folders (FS_Images, FS_Videos, FS_TXT, FS_Code, FS_Dirs, FS_Other).\n")

# help_key = FileSorter()

modes = {
	'-h': help, '--help': help,
	'-t': by_type, '--by-type': by_type,
	'-r': dry_run, '--dry-run': dry_run,
	'-d': by_date, '--by-date': by_date,
	'-s': by_size, '--by-size': by_size,
	'-u': unpack_and_clean, '--unpack-files': unpack_and_clean,
}

try:
	modes[mode](files, path)
except KeyError:
	print('Ключ не найден.')
except TypeError:
	modes[mode]()
# if mode in ['-h', '--help', '']:
# 	modes[mode]()
# else:
# 	modes[mode](files, path)