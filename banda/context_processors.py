def importe_total_carro(request):
    total = 0
    if request.user.is_authenticated or True: # Para que funcione con visitas anónimas
        if 'carrito' in request.session:
            for key, value in request.session['carrito'].items():
                total += int(value['precio']) * value['cantidad']
    return {'importe_total_carro': total}