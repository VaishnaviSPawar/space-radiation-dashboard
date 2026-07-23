def get_recommendation(score):

    if score<25:

        return "SAFE","Normal satellite operation."

    elif score<50:

        return "WATCH","Monitor radiation continuously."

    elif score<75:

        return "DANGER","Backup memory and reduce payload."

    else:

        return "CRITICAL","Enable Safe Mode immediately."