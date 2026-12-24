import os

def getFilenames(directory, extensions):
    '''
    Get all filenames in a directory with the specified extensions.
    '''
    extensions = [ext.lower().lstrip('.') for ext in extensions]
    filenames = []
   
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)

        if os.path.isfile(filepath):
            extension = os.path.splitext(filename)[1].lower().lstrip('.')

            if extension in extensions:
                filenames.append(filepath)

    return sorted(filenames)