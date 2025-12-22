### Current
The script "run\_quantized.py" takes the following arguments
- \-p or --prompt: File containing the template prompt
- \-i or --input: The input stack trace to parse
- \-m or --model: One of "mistral", "codellama" or "starcoder", the target model to use
- \-t or --token: The huggingface token used to pull the model
### Todo
The end goal here is to have a set of scripts that let us fine tune an LLM, and then analyze its performance. Broadly, the next steps would be a script for analyzing the performance on stack trace parsing to get early results, and then a scipt for fine-tuning. The analysis script would just feed the run\_quantized scripts a series of stack traces and check the accuracy of the responses.
