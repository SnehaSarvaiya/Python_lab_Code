import os 
import shutil
src_file = "sample_file.txt"
renamed_file = "renamed_sample_file.txt"
copied_file = "copied_sample_file.txt"
# rename
try :
 os.rename(src_file, renamed_file)
except FileNotFoundError :
 print("Error:'{renamed_file}'not found for renaming")
except PermissionError:
 print("Error"'{renamed_file}' " Permission denied while renaming the file.")
except OSError as e:
 print(f"Error: An unexpected error occurred while renaming the file: {e}") 
# copy
try :
 shutil.copy(renamed_file, copied_file)
except FileNotFoundError :
 print("Error:'{renamed_file}'not found for copying")
except PermissionError:
 print("Error"'{renamed_file}' " Permission denied while copying the file.")
except OSError as e:
 print(f"Error: An unexpected error occurred while copying the file: {e}")
# delete
try:
 os.remove(copied_file)
except FileNotFoundError:
 print("Error: '{copied_file}' not found for deletion.")
except PermissionError:
 print("Error: Permission denied while deleting the file '{copied_file}'.")
except OSError as e:
 print("Error:""An unexpected error occured during deleting the file")