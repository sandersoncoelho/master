
#!/bin/bash

DIR="/home/sanderson/master/usp/exercicios/yolo26_app/dataset/images/train"

for file in "$DIR"/*_aug_[0-9].png; do
    [ -e "$file" ] || continue
    rm -- "$file"
done

DIR="/home/sanderson/master/usp/exercicios/yolo26_app/dataset/labels/train"

for file in "$DIR"/*_aug_[0-9].txt; do
    [ -e "$file" ] || continue
    rm -- "$file"
done
