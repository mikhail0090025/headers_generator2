import kagglehub
import os
from sklearn.model_selection import train_test_split

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset

import transformers
from transformers import T5Tokenizer, T5ForConditionalGeneration, Trainer, TrainingArguments
from transformers import BertModel, BertTokenizer
from transformers import BartForConditionalGeneration, BartTokenizer
from model_manager import split_file, combine_files, path_to_file

max_length = 256
max_header_length = 64

parts = [path_to_file + f".part{i}" for i in range(1, 6+1)]
combine_files(path_to_file, parts)
print("File combined successfully.")

drive_save_path = os.path.join(os.getcwd(), 'bart_title_finetuned_night')

model = BartForConditionalGeneration.from_pretrained(drive_save_path, early_stopping=True)
tokenizer = BartTokenizer.from_pretrained(drive_save_path)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)

print(f"Model and tokenizer loaded from {drive_save_path}")


def get_header(text):
    input_ids = tokenizer(text, return_tensors='pt').input_ids.to(model.device)

    # Generate output
    outputs = model.generate(input_ids)
    generated_header = tokenizer.decode(outputs[0], skip_special_tokens=True)
    print("Generated header:", generated_header)

    return generated_header