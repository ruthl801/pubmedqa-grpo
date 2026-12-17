# MediBloom 🌸: PubMedQA yes / no / maybe

# The app link : 
  https://pubmedapp-grpo-epuqg3vkpwbzbuo27l8v4f.streamlit.app/

Task: 

 read a medical research question with its context and answer `yes`, `no` or `maybe`.


Data:

 [PubMedQA](https://huggingface.co/datasets/qiaojin/PubMedQA) (`pubmed_qa`), split 700 / 150 / 150.


Model:

 Qwen2.5-0.5B-Instruct, trained with GRPO (TRL) and LoRA.


Reward:

 1 if the final answer is correct, else 0.

## Before / after (test set)

| Model | Test accuracy |
|---|---|
| Base | 53.3% |
| Trained | 67.3% |
Always-majority: 0.5866666666666667
Trained predictions: Counter({'yes': 129, 'no': 21})


our Model on hugging face : https://huggingface.co/wiesy/qwen-pubmedqa-grpo


## Run the app

```bash
pip install -r requirements.txt
export MODEL_ID=wiesy/qwen-pubmedqa-grpo   
streamlit run app.py
```
or try 

```bash
 pip install -r requirements.txt
 $env:MODEL_ID = "wiesy/qwen-pubmedqa-grpo"
 python -m streamlit run app.py
```
Open http://localhost:8501, attach a context with 📎, then ask your question.


the 5 examples : 

QUESTION: Does diabetes mellitus influence the efficacy of FDG-PET in the diagnosis of cervical cancer?
CORRECT: no
BEFORE: Final answer: yes
AFTER: Final answer: Yes
REWARD: 0.0 
--------------------------------------------------------------------------------
QUESTION: Do preoperative statins reduce atrial fibrillation after coronary artery bypass grafting?
CORRECT: yes
BEFORE: Final answer: yes
AFTER: Final answer: Yes
REWARD: 1.0 
--------------------------------------------------------------------------------
QUESTION: Does successful completion of the Perinatal Education Programme result in improved obstetric practice?
CORRECT: no
BEFORE: Final answer: yes
AFTER: Final answer: Yes
REWARD: 0.0 
--------------------------------------------------------------------------------
QUESTION: Fulfilling human resources development goal in West Africa: can the training of ophthalmologist diplomates be improved?
CORRECT: yes
BEFORE: Final answer: yes

The survey data provided indicates that there is a clear need for improvement in the training of ophthalmologist diplomates in West Africa. While the majority of respondents feel the program is well structured and training allowances are adequate, there are several areas where improvements could be made:

- Lack of flexibility in post placement options
- Short duration of the course
- Poor accommodation facilities
- Inadequate sponsorship
- Short training allowance period
- Inadequate incentives for trainers/training hospitals

However, these issues suggest that significant progress can still be made in enhancing the quality and accessibility of the training program. Improvements might
AFTER: Final answer: Yes

The survey data provided indicates that there is potential for improvement in fulfilling the human resources development goal of enhancing the training of ophthalmologist diplomates in West Africa. While the survey results show some positive aspects such as satisfactory structure, adequate training allowances, and a sense of fulfillment among most participants, there are also areas where improvements could be made, particularly regarding the lack of adequate sponsorship and the need for better accommodation facilities. These issues suggest that while the current program has shown promise, there may still be room for further enhancement in terms of resource allocation and support mechanisms.
REWARD: 1.0 
--------------------------------------------------------------------------------
QUESTION: Hepatic arterial embolization for unresectable hepatocellular carcinomas: do technical factors affect prognosis?
CORRECT: yes
BEFORE: Final answer: yes
AFTER: Final answer: Yes
REWARD: 1.0 
--------------------------------------------------------------------------------
