def calculate_rti(speed,density,bz,flux):

    speed=min(speed/1000,1)

    density=min(density/50,1)

    bz=min(abs(bz)/20,1)

    flux=min(flux/5000,1)

    score=(

        0.4*flux+

        0.3*bz+

        0.2*speed+

        0.1*density

    )

    return round(score*100,2)