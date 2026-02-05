import streamlit as st
import pandas as pd
from datetime import datetime

# Configuração da página
st.set_page_config(
    page_title="Analisador MOSAIC-UBERABA",
    page_icon="📊",
    layout="wide"
)

# CSS customizado para links abrirem em nova aba
st.markdown("""
<style>
    /* Links abrem em nova aba sem focar */
    a[target="_blank"] {
        cursor: pointer;
    }
</style>
""", unsafe_allow_html=True)

# Título
st.title("🛡️ SENTINELA MOSAIC")
st.divider()

# Upload de arquivos
col1, col2 = st.columns(2)

with col1:
    st.subheader("📁 Arquivo do Dia Atual")
    current_file = st.file_uploader(
        "Selecione o arquivo CSV do dia atual",
        type=['csv'],
        key='current'
    )

with col2:
    st.subheader("📁 Arquivo do Dia Anterior")
    previous_file = st.file_uploader(
        "Selecione o arquivo CSV do dia anterior",
        type=['csv'],
        key='previous'
    )

st.divider()

# Linhas de corte
st.subheader("🔍 Linhas de Corte")
st.markdown("*Velocity/Temperature/Acceleration: lógica **OU** | Porcentagem: lógica **E***")

col1, col2, col3, col4 = st.columns(4)

with col1:
    velocity_cutoff = st.number_input(
        "Velocity (mínimo dia anterior)",
        min_value=0.0,
        value=0.0,
        step=0.1,
        help="Exemplo: 2"
    )

with col2:
    temperature_cutoff = st.number_input(
        "Temperature (mínimo dia anterior)",
        min_value=0.0,
        value=0.0,
        step=0.1,
        help="Exemplo: 35"
    )

with col3:
    acceleration_cutoff = st.number_input(
        "Acceleration (mínimo dia anterior)",
        min_value=0.0,
        value=0.0,
        step=0.01,
        format="%.4f",
        help="Exemplo: 0.3"
    )

with col4:
    percentage_cutoff = st.number_input(
        "Porcentagem (% mínima de variação)",
        min_value=0.0,
        value=0.0,
        step=1.0,
        help="Filtro E: considera apenas variações POSITIVAS (aumento). Ex: 60 mostra registros onde pelo menos uma métrica aumentou ≥60%"
    )

st.divider()

# Função para processar dados
def process_data(current_file, previous_file, vel_cut, temp_cut, accel_cut, percent_cut):
    try:
        # Ler arquivos CSV
        df_current = pd.read_csv(current_file)
        df_previous = pd.read_csv(previous_file)
        
        # Filtrar apenas MOSAIC-UBERABA
        df_current = df_current[df_current['depth_1'].str.contains('UBERABA', na=False)]
        df_previous = df_previous[df_previous['depth_1'].str.contains('UBERABA', na=False)]
        
        st.info(f"✅ Dia Atual: {len(df_current)} registros UBERABA | Dia Anterior: {len(df_previous)} registros UBERABA")
        
        # Contadores de filtros
        filter_stats = {
            'velocity': 0,
            'temperature': 0,
            'acceleration': 0,
            'percentage': 0
        }
        
        # Função auxiliar para converter valores
        def safe_float(value):
            try:
                if pd.isna(value) or value == '-' or value == '':
                    return 0
                return float(value)
            except (ValueError, TypeError):
                return 0
        
        # Criar dicionário do dia anterior por spotId
        previous_dict = {}
        for _, row in df_previous.iterrows():
            if pd.notna(row['spotId']):
                previous_dict[row['spotId']] = {
                    'velocity': safe_float(row['velocity']),
                    'temperature': safe_float(row['temperature']),
                    'acceleration': safe_float(row['acceleration'])
                }
        
        # Processar dados
        results = []
        
        for _, row in df_current.iterrows():
            spot_id = row['spotId']
            
            if pd.isna(spot_id) or spot_id not in previous_dict:
                continue
            
            prev_data = previous_dict[spot_id]
            
            # Valores atuais
            curr_velocity = safe_float(row['velocity'])
            curr_temperature = safe_float(row['temperature'])
            curr_acceleration = safe_float(row['acceleration'])
            
            # Calcular relações percentuais - Nova fórmula: ((atual / anterior) × 100) - 100
            vel_relation = ((curr_velocity / prev_data['velocity']) * 100) - 100 if prev_data['velocity'] != 0 else None
            temp_relation = ((curr_temperature / prev_data['temperature']) * 100) - 100 if prev_data['temperature'] != 0 else None
            accel_relation = ((curr_acceleration / prev_data['acceleration']) * 100) - 100 if prev_data['acceleration'] != 0 else None
            
            # Aplicar linhas de corte
            # Lógica OU para velocity, temperature e acceleration
            # Lógica E para porcentagem (se ativo, deve passar independente)
            
            basic_filters_active = vel_cut > 0 or temp_cut > 0 or accel_cut > 0
            
            # Se algum filtro básico estiver ativo, precisa passar em pelo menos um
            if basic_filters_active:
                passed_basic = False
                passed_filters = []
                
                if vel_cut > 0 and prev_data['velocity'] >= vel_cut:
                    passed_basic = True
                    passed_filters.append('velocity')
                    filter_stats['velocity'] += 1
                if temp_cut > 0 and prev_data['temperature'] >= temp_cut:
                    passed_basic = True
                    passed_filters.append('temperature')
                    filter_stats['temperature'] += 1
                if accel_cut > 0 and prev_data['acceleration'] >= accel_cut:
                    passed_basic = True
                    passed_filters.append('acceleration')
                    filter_stats['acceleration'] += 1
                
                # Se não passou em nenhum filtro básico, pula
                if not passed_basic:
                    continue
            
            # Filtro de porcentagem é aplicado como E (sempre que estiver ativo)
            # Considera apenas variações POSITIVAS
            if percent_cut > 0:
                vel_variation = vel_relation if vel_relation is not None and vel_relation > 0 else 0
                temp_variation = temp_relation if temp_relation is not None and temp_relation > 0 else 0
                accel_variation = accel_relation if accel_relation is not None and accel_relation > 0 else 0
                
                # Deve ter pelo menos uma variação POSITIVA >= percent_cut
                if vel_variation < percent_cut and temp_variation < percent_cut and accel_variation < percent_cut:
                    continue
                
                filter_stats['percentage'] += 1
            
            # Criar URL do spot
            spot_url = f"https://dyp.dynamox.solutions/68ac661ae272e5d036550c35/spot-viewer/{spot_id}/2025-11-06T00:00:00-03:00/2026-02-04T18:59:59-03:00?tab=telemetry"
            
            # Mapear analysisStatus
            status_map = {
                'NO-ALERT': 'Normal',
                'A1': 'Alerta',
                'A2': 'Intervenção'
            }
            analysis_status = row['analysisStatus'] if pd.notna(row['analysisStatus']) else ''
            status_display = status_map.get(analysis_status, analysis_status)
            
            # Formatar data
            last_sync = row['spotLastSync'] if pd.notna(row['spotLastSync']) else ''
            if last_sync:
                try:
                    # Tentar parsear e formatar a data
                    date_obj = pd.to_datetime(last_sync)
                    last_sync = date_obj.strftime('%d/%m/%Y %H:%M:%S')
                except:
                    pass
            
            results.append({
                'Máquina': row['machineName'] if pd.notna(row['machineName']) else '',
                'Subconjunto': row['subsetName'] if pd.notna(row['subsetName']) else '',
                'Criticidade': row['machineNameClass'] if pd.notna(row['machineNameClass']) else '',
                'Ponto de Monitoramento': row['spotName'] if pd.notna(row['spotName']) else '',
                'Laudo Atual': status_display,
                'Velocity Atual': round(curr_velocity, 2),
                'Velocity %': round(vel_relation, 2) if vel_relation is not None else 'N/A',
                'Temperature Atual': round(curr_temperature, 2),
                'Temperature %': round(temp_relation, 2) if temp_relation is not None else 'N/A',
                'Acceleration Atual': round(curr_acceleration, 4),
                'Acceleration %': round(accel_relation, 2) if accel_relation is not None else 'N/A',
                'Link': spot_url,
                'Data da Última Sincronização': last_sync,
                '_status_original': analysis_status  # Para uso interno
            })
        
        # Mostrar estatísticas dos filtros aplicados
        basic_filters_active = vel_cut > 0 or temp_cut > 0 or accel_cut > 0
        if basic_filters_active or percent_cut > 0:
            filter_info = []
            
            if basic_filters_active:
                filter_info.append("**Filtros básicos (lógica OU):**")
                if vel_cut > 0:
                    filter_info.append(f"  • Velocity ≥ {vel_cut}: {filter_stats['velocity']} registros")
                if temp_cut > 0:
                    filter_info.append(f"  • Temperature ≥ {temp_cut}: {filter_stats['temperature']} registros")
                if accel_cut > 0:
                    filter_info.append(f"  • Acceleration ≥ {accel_cut}: {filter_stats['acceleration']} registros")
            
            if percent_cut > 0:
                filter_info.append(f"\n**Filtro de porcentagem (lógica E):**")
                filter_info.append(f"  • Variação ≥ {percent_cut}%: {filter_stats['percentage']} registros passaram")
            
            st.info("🔍 " + "\n\n".join(filter_info))
        
        return pd.DataFrame(results)
    
    except Exception as e:
        st.error(f"❌ Erro ao processar dados: {str(e)}")
        return None

# Botão processar
if st.button("🚀 Processar Dados", type="primary", use_container_width=True):
    if current_file is None or previous_file is None:
        st.warning("⚠️ Por favor, carregue ambos os arquivos CSV antes de processar.")
    else:
        with st.spinner("Processando dados..."):
            results_df = process_data(
                current_file,
                previous_file,
                velocity_cutoff,
                temperature_cutoff,
                acceleration_cutoff,
                percentage_cutoff
            )
            
            if results_df is not None and not results_df.empty:
                st.session_state['results'] = results_df
                st.success(f"✅ Processamento concluído! {len(results_df)} registros encontrados.")
            elif results_df is not None:
                st.warning("⚠️ Nenhum registro encontrado com os critérios especificados.")
            else:
                st.error("❌ Erro no processamento.")

# Exibir resultados
if 'results' in st.session_state and not st.session_state['results'].empty:
    st.divider()
    st.subheader(f"📋 Resultados: {len(st.session_state['results'])} registros")
    
    # Botão download XLSX
    from io import BytesIO
    from openpyxl.styles import PatternFill, Font
    
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        # Criar cópia sem a coluna interna
        df_export = st.session_state['results'].drop(columns=['_status_original']).copy()
        df_export.to_excel(writer, index=False, sheet_name='Análise MOSAIC')
        
        # Ajustar largura das colunas e colorir células
        workbook = writer.book
        worksheet = writer.sheets['Análise MOSAIC']
        
        # Cores para os status
        yellow_fill = PatternFill(start_color='FFFF00', end_color='FFFF00', fill_type='solid')
        red_fill = PatternFill(start_color='FF0000', end_color='FF0000', fill_type='solid')
        white_font = Font(color='FFFFFF', bold=True)
        
        # Ajustar largura das colunas
        for idx, col in enumerate(df_export.columns, 1):
            max_length = max(
                df_export[col].astype(str).apply(len).max(),
                len(col)
            ) + 2
            col_letter = worksheet.cell(row=1, column=idx).column_letter
            worksheet.column_dimensions[col_letter].width = min(max_length, 50)
        
        # Colorir células de Laudo Atual
        laudo_col_idx = df_export.columns.get_loc('Laudo Atual') + 1
        for row_idx in range(2, len(df_export) + 2):
            # Pegar o valor original do status
            status_original = st.session_state['results'].iloc[row_idx - 2]['_status_original']
            cell = worksheet.cell(row=row_idx, column=laudo_col_idx)
            
            if status_original == 'A1':
                cell.fill = yellow_fill
            elif status_original == 'A2':
                cell.fill = red_fill
                cell.font = white_font
    
    xlsx_data = output.getvalue()
    st.download_button(
        label="📥 Baixar Relatório Excel",
        data=xlsx_data,
        file_name=f"sentinela_mosaic_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )
    
    st.divider()
    
    # Aviso sobre links
    st.info("💡 **Dica:** Para abrir os links sem sair da página, use **botão do meio do mouse** ou **Ctrl+Shift+Clique** (Windows) / **Cmd+Shift+Clique** (Mac)")
    
    # Configurar exibição visual da tabela
    df_display = st.session_state['results'].drop(columns=['_status_original']).copy()
    
    # Função para colorir status
    def color_status(val):
        if val == 'Alerta':
            return 'background-color: #FFFF00; color: #000000; font-weight: bold'
        elif val == 'Intervenção':
            return 'background-color: #FF0000; color: #FFFFFF; font-weight: bold'
        elif val == 'Normal':
            return 'background-color: #dcfce7; color: #166534; font-weight: bold'
        return ''
    
    # Função para colorir percentuais
    def color_percentage(val):
        if isinstance(val, str):
            return ''
        if val < -10:
            return 'background-color: #dbeafe; color: #1e40af'
        elif val > 10:
            return 'background-color: #fef3c7; color: #92400e'
        return ''
    
    # Aplicar estilos
    styled_df = df_display.style.applymap(
        color_status, 
        subset=['Laudo Atual']
    ).applymap(
        color_percentage,
        subset=['Velocity %', 'Temperature %', 'Acceleration %']
    ).format({
        'Velocity Atual': '{:.2f}',
        'Velocity %': lambda x: f'{x:.2f}%' if isinstance(x, (int, float)) else x,
        'Temperature Atual': '{:.2f}',
        'Temperature %': lambda x: f'{x:.2f}%' if isinstance(x, (int, float)) else x,
        'Acceleration Atual': '{:.4f}',
        'Acceleration %': lambda x: f'{x:.2f}%' if isinstance(x, (int, float)) else x,
    })
    
    # Exibir tabela estilizada
    st.dataframe(
        styled_df,
        use_container_width=True,
        height=600,
        column_config={
            "Máquina": st.column_config.TextColumn("Máquina", width="medium"),
            "Subconjunto": st.column_config.TextColumn("Subconjunto", width="medium"),
            "Criticidade": st.column_config.TextColumn("Criticidade", width="small"),
            "Ponto de Monitoramento": st.column_config.TextColumn("Ponto de Monitoramento", width="medium"),
            "Laudo Atual": st.column_config.TextColumn("Laudo Atual", width="small"),
            "Velocity Atual": st.column_config.NumberColumn("Velocity Atual", format="%.2f"),
            "Velocity %": st.column_config.TextColumn("Velocity %", width="small"),
            "Temperature Atual": st.column_config.NumberColumn("Temperature Atual", format="%.2f"),
            "Temperature %": st.column_config.TextColumn("Temperature %", width="small"),
            "Acceleration Atual": st.column_config.NumberColumn("Acceleration Atual", format="%.4f"),
            "Acceleration %": st.column_config.TextColumn("Acceleration %", width="small"),
            "Link": st.column_config.LinkColumn("Link Spot", display_text="🔗 Ver"),
            "Data da Última Sincronização": st.column_config.TextColumn("Data da Última Sincronização", width="medium")
        }
    )
    
    # Estatísticas resumidas
    st.divider()
    st.subheader("📊 Estatísticas Resumidas")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total de Registros", len(st.session_state['results']))
    
    with col2:
        status_counts = st.session_state['results']['Laudo Atual'].value_counts()
        st.metric("Pontos com Laudo de Alerta", status_counts.get('Alerta', 0))
    
    with col3:
        st.metric("Pontos com Laudo de Intervenção", status_counts.get('Intervenção', 0))
    
    with col4:
        st.metric("Pontos com Laudo Normal", status_counts.get('Normal', 0))

# Rodapé
st.divider()
st.markdown("""
### 📖 Como usar:
1. **Carregue os arquivos CSV** do dia atual e do dia anterior
2. **Configure as linhas de corte** (opcional):
   - **Velocity, Temperature, Acceleration**: Lógica **OU** - passa se atender **pelo menos um**
   - **Porcentagem**: Lógica **E** - deve atender **sempre** quando ativo (além dos filtros básicos)
3. **Clique em Processar Dados**
4. **Baixe o Excel** com os resultados

### 💡 Exemplos de filtros:

**Exemplo 1:** Apenas aumentos significativos
- Velocity = 0, Temperature = 0, Acceleration = 0, **Porcentagem = 80**
- **Resultado:** Todos os registros onde pelo menos uma métrica **aumentou** ≥ 80%

**Exemplo 2:** Temperature alta E aumento significativo
- Velocity = 0, **Temperature = 40**, Acceleration = 0, **Porcentagem = 15**
- **Resultado:** Registros com Temperature ≥ 40 **E** aumento ≥ 15%

**Exemplo 3:** Velocity OU Temperature, mas COM aumento
- **Velocity = 2**, **Temperature = 40**, Acceleration = 0, **Porcentagem = 10**
- **Resultado:** Registros com (Velocity ≥ 2 **OU** Temperature ≥ 40) **E** aumento ≥ 10%

**Nota:** O filtro de porcentagem considera apenas variações **positivas** (aumentos)
""")


