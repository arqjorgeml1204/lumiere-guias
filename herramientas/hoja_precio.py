"""Hace precio/cuenta-precio.xlsx. Uso: python herramientas/hoja_precio.py (después se abre y se guarda en Excel para dejar los resultados calculados)."""
import pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
AM, NO, GR, VE = 'FFF2B8', '0B1220', 'F3F4F6', '15803D'
F = lambda **k: Font(name='Calibri', **k); P = lambda c: PatternFill('solid', fgColor=c); B = Border(bottom=Side(style='thin', color='D1D5DB'))
w = Workbook(); s = w.active; s.title = 'La cuenta'
def hoja(s, anchos):
    s.sheet_view.showGridLines = False
    for c, a in anchos.items(): s.column_dimensions[c].width = a
hoja(s, {'A': 3, 'B': 48, 'C': 18, 'D': 44})
def tit(s, t, sub, fin):
    s.merge_cells(f'B2:{fin}2'); s['B2'] = t; s['B2'].font = F(size=20, bold=True, color='FFFFFF'); s['B2'].fill = P(NO); s['B2'].alignment = Alignment(vertical='center', indent=1); s.row_dimensions[2].height = 40
    s.merge_cells(f'B3:{fin}3'); s['B3'] = sub; s['B3'].font = F(size=11, color='6B7280'); s.row_dimensions[3].height = 22
tit(s, 'Cobra por lo que ahorra, no por horas', 'Cambia solo las celdas amarillas. Lo demás se calcula solo.', 'D')
def sec(f, t): s[f'B{f}'] = t; s[f'B{f}'].font = F(size=13, bold=True)
def fila(f, a, v, fmt, nota='', dato=False, fuerte=False):
    s[f'B{f}'] = a; s[f'C{f}'] = v; s[f'D{f}'] = nota; c = s[f'C{f}']; c.number_format = fmt; c.alignment = Alignment(horizontal='right'); s[f'D{f}'].font = F(size=10, color='6B7280'); s[f'D{f}'].alignment = Alignment(wrap_text=True, vertical='center', indent=1); s[f'B{f}'].font = F(size=12, bold=fuerte); c.font = F(size=16 if fuerte else 12, bold=True, color=VE if fuerte else '111827'); s.row_dimensions[f].height = 30 if fuerte else 24
    for q in 'BCD': s[f'{q}{f}'].border = B
    if dato: c.fill = P(AM)
M = '"$"#,##0'
sec(5, 'Lo que te contesta tu cliente')
fila(6, 'Horas a la semana capturando a mano', 10, '0.0', 'Pregunta 1: ¿quién lo hace y cuántas horas?', True)
fila(7, 'Lo que le cuesta esa hora', 100, M, 'Su sueldo mensual entre 160', True)
fila(8, 'Semanas al año', 52, '0', '', True)
sec(10, 'Tu cotización')
fila(11, 'Precio de tu app', 20000, M, '', True)
fila(12, 'Mensualidad: la cuidas, la respaldas y contestas', 800, M, 'Pon 0 si no la cobras', True)
sec(14, 'Lo que le enseñas')
fila(15, 'Tira a la semana', '=C6*C7', M)
fila(16, 'Tira al año', '=C15*C8', M, 'Abre tu cotización con este número', fuerte=True)
fila(17, 'Tu app se paga sola en (meses)', '=IF(C16>0,ROUNDUP(C11/(C16/12),0),"—")', '0', 'Precio de la app entre lo que tira cada mes', fuerte=True)
fila(18, 'Lo que se queda tu cliente el primer año', '=C16-C11-12*C12', M, 'Ya pagada la app y doce mensualidades')
fila(19, 'Lo que se queda cada año después', '=C16-12*C12', M)
fila(20, 'Lo que entra a tu bolsa el primer año', '=C11+12*C12', M)
s.merge_cells('B22:D22'); s['B22'] = '=IF(C18>0,"Dilo así: hoy tiras "&TEXT(C16,"$#,##0")&" al año. Mi app cuesta "&TEXT(C11,"$#,##0")&" y se paga sola en "&C17&" meses.","Con estos números tu cliente pierde el primer año: baja el alcance o busca más horas que ahorrarle.")'
s['B22'].font = F(size=13, bold=True); s['B22'].fill = P(GR); s['B22'].alignment = Alignment(wrap_text=True, vertical='center', indent=1); s.row_dimensions[22].height = 52
s.merge_cells('B24:D24'); s['B24'] = 'Hecho por Lumière Autómata · @lumiereautomata'; s['B24'].font = F(size=10, color='6B7280')
v = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1='0', showErrorMessage=True, errorTitle='Número', error='Escribe un número de 0 en adelante.'); s.add_data_validation(v)
for c in ('C6', 'C7', 'C8', 'C11', 'C12'): v.add(c)
q = w.create_sheet('Cotización'); hoja(q, {'A': 3, 'B': 60, 'C': 20})
tit(q, 'Cotización', 'Los números salen de la otra hoja. Cambia lo amarillo y expórtala en PDF.', 'C')
R = [('Cliente', '[nombre del cliente]', '', 1), ('Proyecto', '[qué hace la app]', '', 1), None, ('Hoy pierdes al año', "='La cuenta'!C16", M, 2), ('La app', "='La cuenta'!C11", M, 0), ('Se paga sola en (meses)', "='La cuenta'!C17", '0', 0), ('Mensualidad', "='La cuenta'!C12", M, 0), None,
     ('Anticipo para empezar (50 %)', "='La cuenta'!C11*0.5", M, 0), ('Contra entrega (50 %)', "='La cuenta'!C11-C13", M, 0), ('Fecha de entrega', '[día y mes]', '', 1), None, ('Queda fuera', '[tienda, app, robot]', '', 1), ('Rondas de cambios incluidas', 2, '0', 1), ('Cambio extra, por hora', 800, M, 1)]
for k, r in enumerate(R):
    f = 5+k
    if not r: continue
    a, x, fm, t = r; q[f'B{f}'] = a; c = q[f'C{f}']; c.value = x; c.number_format = fm or 'General'; c.alignment = Alignment(horizontal='right', wrap_text=True); q[f'B{f}'].font = F(size=12, bold=t == 2); c.font = F(size=18 if t == 2 else 12, bold=True); q.row_dimensions[f].height = 34 if t == 2 else 24
    for z in 'BC': q[f'{z}{f}'].border = B
    if t == 1: c.fill = P(AM)
for h, z in ((s, 'A1:D24'), (q, 'A1:C19')): h.print_area = z; h.page_setup.fitToWidth = 1; h.page_setup.fitToHeight = 1; h.sheet_properties.pageSetUpPr.fitToPage = True
o = pathlib.Path(__file__).parent.parent/'precio'; o.mkdir(exist_ok=True); w.properties.creator = 'Lumière Autómata'; w.save(o/'cuenta-precio.xlsx'); print('lista')
