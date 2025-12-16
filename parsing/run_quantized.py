#!/usr/bin/env python

from huggingface_hub import login
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
import torch
import argparse

def setup_model(model_id):
    tokenizer = AutoTokenizer.from_pretrained(model_id)

    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype="float16"
    )

    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        device_map="auto",
        quantization_config=bnb_config,
        dtype="float16"
    )

    return tokenizer, model


def setup_prompt(prompt_file_path, trace_file_path):
    prompt_str = ''
    trace_file_str = ''

    with open(prompt_file_path, 'r') as prompt_file:
        prompt_str = prompt_file.read()

    with open(trace_file_path, 'r') as trace_file:
        trace_file_str = trace_file.read()

    return prompt_str.replace('{CRASH_STACK}', trace_file_str)
        

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('-p', '--prompt')
    parser.add_argument('-i', '--input')
    parser.add_argument('-m', '--model')
    parser.add_argument('-t', '--token')

    args = parser.parse_args()

    with open(args.token, 'r') as token_file:
        login(token_file.read().strip())

    model = ''
    if args.model == 'codellama':
        model = "codellama/CodeLlama-70b-Instruct-hf"
    elif args.model == 'mistral':
        model = 'mistralai/Mistral-7b-Instruct-v0.3'
    elif args.model == 'starcoder':
        model = 'bigcode/starcoder2-7b'
    else:
        print('Model "args.model" not found.')
        return 1

    tokenizer, model = setup_model(model)
    prompt = setup_prompt(args.prompt, args.input)

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    outputs = model.generate(**inputs, max_new_tokens=16)
    print(tokenizer.decode(outputs[0], skip_special_tokens=True))

if __name__ == '__main__':
    main()
