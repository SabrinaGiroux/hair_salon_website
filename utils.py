import secrets
import os
from PIL import Image
from flask import current_app

def save_image(form_file):
     #  generate a random filename and use the same extension as the original filename
     randon_file_name = secrets.token_hex(8)
     f_name, f_ext = os.path.splitext(form_file.filename)
     new_filename = randon_file_name+f_ext
     
     #set the full path, resize the image, and store(save) the resized image.
     new_file_path = os.path.join(current_app.root_path, 'static/images/profile', new_filename)
     
     #verify the image
     form_file.seek(0)
     try:
          img = Image.open(form_file)
          img.verify()
     except:
          app.logger.debug("User added file that wasn't an image. Returning default...")
          return 'profile-placeholder.jpeg'

     #resize the image
     image_new_size= (64,64)
     i= Image.open(form_file)
     i.thumbnail(image_new_size)
     i.save(new_file_path, 'jpeg')
     return new_filename