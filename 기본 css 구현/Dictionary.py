score = {
    'math': 97,
    'eng': 89,
    'kor': 93
}


score['math'] = 2

print(score['math'])

score['coding'] = 9
print(score['coding'])


if 'music' in score:
    print(score['music'])

else:
    score['music'] = 0