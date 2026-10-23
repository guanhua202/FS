# ——————————————————— 🗂️ File Sorter
# ✅ Create dirs in main PATH
# ✅ Move the photos to the Images folder and the videos to the Videos folder
# ✅ Move the txt file to the TXT and the code to the Code folder
# ✅ Add a help mode (Help book)
# ✅ Add a new function reset last changes
# ✅ Fix function load_changes_to_log

# o Create folder with name Day and Month file, and move the file his


import os
import sys
import datetime
from time import sleep
from time import ctime

print('\n—————————————— 🗂️ File Sorter')

path = '.' if len(sys.argv) < 2 else sys.argv[1] # Work PATH
mode = '-h' if len(sys.argv) < 3 else sys.argv[2] # Select mode

files = os.listdir(path)
os.chdir(path)

def dry_run(unsorted_files, path):
	display_text("simple output", os.path.abspath(path))

	files = {}

	for index, file in enumerate(unsorted_files):
		files[file] = os.path.abspath(file)

		if os.path.isdir(file) and os.listdir(file) != []:
			print(f"{index + 1}. {file} ———>", *os.listdir(file))
		else:
			print(f"{index + 1}. {file}")

	load_changes_to_log(files)

def by_type(unsorted_files, path):

	display_text("TYPE FILE", path)

	sort_files = sorted(unsorted_files, key=lambda file: os.path.splitext(file)[1])
	
	txt = ['.txt', '.docx']
	code = ['.py', '.html', '.css', '.js', '.sh', '.cpp', '.cs', '.php']
	images = ['.jpg', '.png', '.gif']
	videos = ['.mp4', '.webp']

	os.makedirs('TXT', exist_ok=True)
	os.makedirs('Code', exist_ok=True)
	os.makedirs('Images', exist_ok=True)
	os.makedirs('Videos', exist_ok=True)
	os.makedirs('Dirs', exist_ok=True)

	files = {}

	def change_dir(old_path, new_path):
		return os.rename(old_path, new_path), new_path

	for index, file in enumerate(sort_files):
		print(f"{index + 1}. { file.ljust(len(max( unsorted_files, key=len ))) } | Packing successfully ✓")

		if file not in ['Dirs','Images', 'Videos', 'TXT', 'Code'] and file != sys.argv[0] and file != '.git':
			if os.path.splitext(file)[1] in images:
				change_dir(os.path.abspath(file), os.path.join(os.path.abspath('Images'), file))
				# --------------------------------------------------------------------
				files[os.path.split(os.path.abspath(file))[1]] = os.path.abspath(file)
			elif os.path.splitext(file)[1] in videos:
				change_dir(os.path.abspath(file), os.path.join(os.path.abspath('Videos'), file))
				# --------------------------------------------------------------------
				files[os.path.split(os.path.abspath(file))[1]] = os.path.abspath(file)
			elif os.path.splitext(file)[1] in txt:
				change_dir(os.path.abspath(file), os.path.join(os.path.abspath('TXT'), file))
				# --------------------------------------------------------------------
				files[os.path.split(os.path.abspath(file))[1]] = os.path.abspath(file)
			elif os.path.splitext(file)[1] in code:
				change_dir(os.path.abspath(file), os.path.join(os.path.abspath('Code'), file))
				# --------------------------------------------------------------------
				files[os.path.split(os.path.abspath(file))[1]] = os.path.abspath(file)
			elif os.path.splitext(file)[1] == '':
				change_dir(os.path.abspath(file), os.path.join(os.path.abspath('Dirs'), file))
				# --------------------------------------------------------------------
				files[os.path.split(os.path.abspath(file))[1]] = os.path.abspath(file)

	load_changes_to_log(files)

def by_date(unsorted_files, path):
	display_text("CREATION/CHANGED/MODIFICATION", path)

	def pars_metadata(file):
		time = ctime(os.path.getmtime(file)).split()
		months = ['', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec',]

		y, m, d = int(time[4]), months.index(time[1]), int(time[2])
		H, M, S = [int(i) for i in time[3].split(':')]

		date = datetime.datetime(y, m, d, H, M, S)

		return date
 
	sort_files = sorted(unsorted_files, key=pars_metadata)

	files = {}

	for index, file in enumerate(sort_files):
		files[file] = os.path.abspath(file)
		print(f"{index + 1}. {file.ljust(len(max(sort_files, key=len)))} | {ctime(os.path.getmtime(file))}")

	load_changes_to_log(files)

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
		new_path = os.path.split(os.path.abspath(filename))[0] # Save the main path

		if filename in ['Dirs','Images', 'Videos', 'TXT', 'Code']: # Если знакомая папка из списка ['Dirs','Images', 'Videos', 'TXT', 'Code']
			if not os.listdir(filename): # Если пуста
				os.removedirs(filename) # Удаляем пустую директорию
				print(f"  ✗ Deleted {filename}")
				continue
			else: # Иначе все файлы переместить назад
				os.chdir(filename)
				print()
				for file in os.listdir():
					source = os.path.abspath(file)
					target = os.path.join(new_path, file)
					os.rename(source, target)
					print(f"  ↩ {file}: {source} → {target}")
				os.chdir("..") # После работы над файлом, возвращаемся назад
				os.removedirs(filename) # Удаляем пустую директорию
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
	print(f'\nYou select sorted filter by {filter_name} in {path}')
	sleep(0.5)
	print('One second...')

def help():
	print(f'Usage: python3 {sys.argv[0]} [FOLDER] [MODE]\n')
	print(f"  {str(" -h,  --help").ljust(25)} Get a help book.")
	print(f"  {str(" -r,  --dry-run").ljust(25)} Simple files output.")
	print(f"  {str(" -s,  --by-size").ljust(25)} File output and his size.")
	print(f"  {str(" -d,  --by-date").ljust(25)} File output and his last date (creation/modification).")
	print(f"  {str(" -u,  --unpack-files").ljust(25)} Unpacking files from folders (Images, Videos, TXT, Code, Dirs).")
	print(f"  {str(" -t,  --by-type").ljust(25)} Distribute the files into folders (Images, Videos, TXT, Code, Dirs).\n")

modes = {
	'-h': help,
	'-t': by_type,
	'-r': dry_run,
	'-d': by_date,
	'-s': by_size,
	'-u': unpack_and_clean,

	'--help': help,
	'--by-type': by_type,
	'--dry-run': dry_run,
	'--by-date': by_date,
	'--by-size': by_size,
	'--unpack-files': unpack_and_clean,
}

if mode in ['-h', '--help']:
	modes[mode]()
else:
	modes[mode](files, path)
