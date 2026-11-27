import glob

def getFilenames(input_directory, extensions):
    filenames = []
    dataset = glob.glob(input_directory)

    for index in range(len(dataset)):
        for extension in extensions:
            if glob.glob(dataset[index] + extension) != []:
                filenames.append(glob.glob(dataset[index] + extension))

    return filenames[0]