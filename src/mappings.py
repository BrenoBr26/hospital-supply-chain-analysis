COLUMN_NAMES: dict[str, str] = {
    # financial_data
    "Date": "data",
    "Expense_Category": "categoria_despesa",
    "Amount": "valor",
    "Description": "descricao",
    # inventory_data
    "Item_ID": "id_item",
    "Item_Type": "tipo_item",
    "Item_Name": "nome_item",
    "Current_Stock": "estoque_atual",
    "Min_Required": "minimo_necessario",
    "Max_Capacity": "capacidade_maxima",
    "Unit_Cost": "custo_unitario",
    "Avg_Usage_Per_Day": "uso_medio_por_dia",
    "Restock_Lead_Time": "prazo_reabastecimento",
    "Vendor_ID": "id_fornecedor",
    # patient_data
    "Patient_ID": "id_paciente",
    "Admission_Date": "data_admissao",
    "Discharge_Date": "data_alta",
    "Primary_Diagnosis": "diagnostico_principal",
    "Procedure_Performed": "procedimento_realizado",
    "Room_Type": "tipo_quarto",
    "Bed_Days": "dias_leito",
    "Supplies_Used": "suprimentos_utilizados",
    "Equipment_Used": "equipamento_utilizado",
    "Staff_Needed": "equipe_necessaria",
    # staff_data
    "Staff_ID": "id_funcionario",
    "Staff_Type": "tipo_funcionario",
    "Shift_Date": "data_turno",
    "Shift_Start_Time": "hora_inicio_turno",
    "Shift_End_Time": "hora_fim_turno",
    "Current_Assignment": "alocacao_atual",
    "Hours_Worked": "horas_trabalhadas",
    "Patients_Assigned": "pacientes_atribuidos",
    "Overtime_Hours": "horas_extras",
    # vendor_data
    "Vendor_Name": "nome_fornecedor",
    "Item_Supplied": "item_fornecido",
    "Avg_Lead_Time (days)": "prazo_medio_entrega_dias",
    "Cost_Per_Item": "custo_por_item",
    "Last_Order_Date": "data_ultimo_pedido",
    "Next_Delivery_Date": "data_proxima_entrega",
}

VALUES: dict[str, str] = {
    # Expense_Category
    "Equipment": "Equipamento",
    "Staffing": "Pessoal",
    "Supplies": "Suprimentos",
    # Description (financial_data)
    "Surgeons' salaries": "Salarios de Cirurgioes",
    "Surgical masks": "Mascaras Cirurgicas",
    "Ventilators": "Ventiladores",
    # Item_Type
    "Consumable": "Consumivel",
    # Item_Name / Item_Supplied
    "Gloves": "Luvas",
    "IV Drip": "Soro Intravenoso",
    "Surgical Mask": "Mascara Cirurgica",
    "Ventilator": "Ventilador",
    "X-ray Machine": "Aparelho de Raio-X",
    # Primary_Diagnosis
    "Appendicitis": "Apendicite",
    "Diabetes": "Diabetes",
    "Fracture": "Fratura",
    "Pneumonia": "Pneumonia",
    # Procedure_Performed
    "Appendectomy": "Apendicectomia",
    "Blood Test": "Exame de Sangue",
    "Chest X-ray": "Raio-X de Torax",
    "MRI": "Ressonancia Magnetica",
    # Room_Type / Current_Assignment
    "General Ward": "Enfermaria Geral",
    "ICU": "UTI",
    # Supplies_Used
    "Gloves, IV": "Luvas, Soro IV",
    "Gown, IV": "Avental, Soro IV",
    "Mask, Gown": "Mascara, Avental",
    # Equipment_Used
    "MRI Machine": "Aparelho de Ressonancia",
    "Surgical Table": "Mesa Cirurgica",
    # Staff_Needed
    "1 Nurse": "1 Enfermeiro(a)",
    "1 Nurse, 1 Doctor": "1 Enfermeiro(a), 1 Medico(a)",
    "2 Surgeons": "2 Cirurgioes",
    # Staff_Type
    "Nurse": "Enfermeiro(a)",
    "Surgeon": "Cirurgiao",
    "Technician": "Tecnico(a)",
    # Current_Assignment
    "ER": "Pronto-Socorro",
    "ICU Surgery": "Cirurgia UTI",
}

FILE_NAME_MAP: dict[str, str] = {
    "financial_data.csv": "dados_financeiros.csv",
    "inventory_data.csv": "dados_estoque.csv",
    "patient_data.csv": "dados_pacientes.csv",
    "staff_data.csv": "dados_funcionarios.csv",
    "vendor_data.csv": "dados_fornecedores.csv",
}

CATEGORICAL_COLUMNS: dict[str, list[str]] = {
    "financial_data.csv": ["Expense_Category", "Description"],
    "inventory_data.csv": ["Item_Type", "Item_Name"],
    "patient_data.csv": [
        "Primary_Diagnosis",
        "Procedure_Performed",
        "Room_Type",
        "Supplies_Used",
        "Equipment_Used",
        "Staff_Needed",
    ],
    "staff_data.csv": ["Staff_Type", "Current_Assignment"],
    "vendor_data.csv": ["Item_Supplied"],
}
