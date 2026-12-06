' ==========================================
' Exportar Tabla Activa a Archivo CSV desde VBA
' ==========================================

Sub ExportarTablaACSV()
    Dim rutaSalida As String
    Dim ws As Worksheet
    
    Set ws = ActiveSheet
    rutaSalida = ThisWorkbook.Path & "\respaldo_adso_" & Format(Date, "yyyy-mm-dd") & ".csv"
    
    ws.Copy
    Application.DisplayAlerts = False
    ActiveWorkbook.SaveAs Filename:=rutaSalida, FileFormat:=xlCSVUTF8
    ActiveWorkbook.Close SaveChanges:=False
    Application.DisplayAlerts = True
    
    MsgBox "Archivo CSV exportado en: " & rutaSalida, vbInformation, "Exportación VBA"
End Sub
