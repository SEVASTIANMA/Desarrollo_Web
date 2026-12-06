' ==========================================
' Búsqueda de Registros con el Método Find en VBA
' ==========================================

Sub BuscarFichaAprendiz()
    Dim termino As String
    Dim celdaEncontrada As Range
    
    termino = InputBox("Ingrese el nombre o ficha a buscar:", "Buscador ADSO")
    If Trim(termino) = "" Then Exit Sub
    
    Set celdaEncontrada = Columns("A:B").Find(What:=termino, LookIn:=xlValues, LookAt:=xlPart)
    
    If Not celdaEncontrada Is Nothing Then
        celdaEncontrada.Select
        MsgBox "Registro encontrado en la fila " & celdaEncontrada.Row, vbInformation, "Resultado"
    Else
        MsgBox "No se encontraron coincidencias para: " & termino, vbExclamation, "Sin resultados"
    End If
End Sub
