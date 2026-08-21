// Importamos React y los Hooks necesarios (useState para variables dinámicas, useEffect para procesos en segundo plano)
import React, { useState, useEffect } from 'react';
// Importamos la hoja de estilos principal
import './App.css';
// Importamos el logo local del CAS
import logoCAS from './assets/logo-cas.png';
// Importamos los componentes de Recharts para construir la gráfica circular
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip, Legend } from 'recharts';

function App() {
  // ==========================================
  // 1. ESTADOS PRINCIPALES DE LA APLICACIÓN
  // ==========================================
  
  // Controla si el frontend está "conectado" al backend/hardware simulado
  const [isConnected, setIsConnected] = useState(false);
  
  // Controla si el proceso de inspección (la faja transportadora y cámara) está activo
  const [isInspecting, setIsInspecting] = useState(false);
  
  // Almacena la fecha y hora actual para mostrarla en tiempo real en la cabecera
  const [currentTime, setCurrentTime] = useState(new Date());

  // ==========================================
  // 2. EFECTOS SECUNDARIOS (CICLO DE VIDA)
  // ==========================================
  
  // useEffect se ejecuta al montar el componente. 
  // Crea un intervalo que actualiza el estado 'currentTime' cada 1 segundo (1000 ms)
  useEffect(() => {
    const timer = setInterval(() => setCurrentTime(new Date()), 1000);
    // Cleanup: Limpiamos el intervalo si el componente se desmonta para evitar fugas de memoria
    return () => clearInterval(timer);
  }, []);

  // ==========================================
  // 3. ESTADO DE DATOS DE PRODUCCIÓN
  // ==========================================
  
  // Objeto que almacena los contadores generales de la producción
  const [stats, setStats] = useState({
    total: 450,
    good: 435,
    defective: 15,
    accuracy: '96.6%',
    avgProcTime: '118 ms',
  });

  // ==========================================
  // 4. ESTADO DEL HISTORIAL (BASE DE DATOS SIMULADA)
  // ==========================================
  
  // Arreglo de objetos que representa las últimas inspecciones realizadas
  const [history, setHistory] = useState([
    { id: '#INS-004', date: '2026-08-20', time: '23:38:12', result: 'GOOD', confidence: '98.5%', procTime: '120 ms' },
    { id: '#INS-003', date: '2026-08-20', time: '23:38:05', result: 'GOOD', confidence: '99.1%', procTime: '115 ms' },
    { id: '#INS-002', date: '2026-08-20', time: '23:37:58', result: 'DEFECTIVE', confidence: '94.2%', procTime: '122 ms' },
    { id: '#INS-001', date: '2026-08-20', time: '23:37:50', result: 'GOOD', confidence: '97.8%', procTime: '116 ms' },
  ]);

  // ==========================================
  // 5. FUNCIONES MANEJADORAS DE EVENTOS (HANDLERS)
  // ==========================================
  
  // Simula la conexión inicial del dashboard con el backend
  const handleConnect = () => setIsConnected(true);
  
  // Inicia el proceso de inspección (habilita cámara y transportador)
  const handleStart = () => setIsInspecting(true);
  
  // Detiene el proceso de inspección
  const handleStop = () => setIsInspecting(false);
  
  // Resetea todas las estadísticas a cero y limpia la tabla del historial
  const handleReset = () => {
    setStats({
      total: 0,
      good: 0,
      defective: 0,
      accuracy: '0%',
      avgProcTime: '0 ms',
    });
    setHistory([]); // Vaciamos el arreglo del historial
  };

  // ==========================================
  // 6. PREPARACIÓN DE DATOS PARA LA GRÁFICA
  // ==========================================
  
  // Formateamos los datos del estado 'stats' para que Recharts los entienda
  const dataProduccion = [
    { name: 'Buenos', value: stats.good },
    { name: 'Defectuosos', value: stats.defective },
  ];
  // Definimos los colores para la gráfica (Cian para Buenos, Rojo para Defectuosos)
  const COLORS = ['#00f2fe', '#dc3545'];

  // ==========================================
  // 7. RENDERIZADO DE LA INTERFAZ (JSX)
  // ==========================================
  return (
    <div className="dashboard-container">
      
      {/* --- CABECERA (HEADER) --- */}
      <header className="top-bar">
        <div className="logo-container">
          <img src={logoCAS} alt="Logo CAS" className="cas-logo" />
        </div>
        <div className="header-titles">
          <h1>INDUSTRIAL VISUAL INSPECTION</h1>
          {/* Mostramos fecha y hora usando los métodos nativos de Javascript aplicados al estado currentTime */}
          <p>Dashboard: Control de Calidad | {currentTime.toLocaleDateString()} - {currentTime.toLocaleTimeString()}</p>
        </div>
        <div className="header-connection">
          {/* Renderizado condicional: Si NO está conectado muestra el botón, si SÍ lo está muestra un badge */}
          {!isConnected ? (
            <button className="btn-connect pulse" onClick={handleConnect}>🔌 Conectar a Backend</button>
          ) : (
            <span className="status-badge">🟢 Conectado</span>
          )}
        </div>
      </header>

      {/* --- BLOQUE SUPERIOR (4 PANELES) --- */}
      {/* Usamos CSS Grid en el frontend para organizar los paneles automáticamente */}
      <main className="dashboard-grid-top">
        
        {/* PANEL 1: CONTROL */}
        <div className="panel control-panel">
          <h2>Panel de Control</h2>
          <div className="button-group">
            {/* Los botones se deshabilitan dependiendo del estado de la conexión y de la inspección para evitar errores de usuario */}
            <button className="btn-start" onClick={handleStart} disabled={!isConnected || isInspecting}>
              ▶ START
            </button>
            <button className="btn-stop" onClick={handleStop} disabled={!isInspecting}>
              ⏹ STOP
            </button>
            <button className="btn-reset" onClick={handleReset} disabled={!isConnected}>
              🔄 RESET STATS
            </button>
          </div>
        </div>

        {/* PANEL 2: ESTADO DEL SISTEMA (HARDWARE/SOFTWARE) */}
        <div className="panel status-panel">
          <h2>Estado del Sistema</h2>
          <ul className="status-list">
            {/* Renderizado condicional avanzado para mostrar el estado de cada subsistema */}
            <li>Cámara: <span>{isConnected ? '🟢 Running' : '🔴 Error'}</span></li>
            <li>IA Edge: <span>{isConnected ? '🟢 Running' : '🔴 Error'}</span></li>
            {/* El transportador pasa a Warning si el sistema está conectado pero en STOP */}
            <li>Transportador: <span>{isConnected ? (isInspecting ? '🟢 Running' : '🟡 Warning') : '🔴 Error'}</span></li>
            <li>Backend: <span>{isConnected ? '🟢 Running' : '🔴 Error'}</span></li>
            <li>Base de Datos: <span>{isConnected ? '🟢 Running' : '🔴 Error'}</span></li>
          </ul>
        </div>

        {/* PANEL 3: VISUALIZACIÓN EN VIVO (CÁMARA) */}
        <div className="panel live-panel">
          <h2>Inspección en Vivo</h2>
          <div className="camera-feed">
            {/* Si estamos inspeccionando, mostramos la imagen de la cámara. Si no, mostramos texto de estado */}
            {isInspecting ? (
              <img 
                src="https://upload.wikimedia.org/wikipedia/commons/b/b9/Capacitors_718.jpg" 
                alt="Live Capacitor Feed" 
                className="live-image" 
              />
            ) : (
              <div className="feed-placeholder">{isConnected ? "Esperando orden de START..." : "Sin conexión"}</div>
            )}
          </div>
          <div className="inspection-data">
            {/* Si no estamos inspeccionando, mostramos guiones "--" para indicar inactividad */}
            <p>Resultado: <span className={isInspecting ? "highlight-green" : ""}>{isInspecting ? 'GOOD' : '--'}</span></p>
            <p>Confianza: <span className="highlight-cyan">{isInspecting ? '98.5%' : '--'}</span></p>
            <p>Tiempo Proceso: <span className="highlight-cyan">{isInspecting ? '120 ms' : '--'}</span></p>
          </div>
        </div>

        {/* PANEL 4: TARJETAS DE ESTADÍSTICAS */}
        <div className="panel stats-panel">
          <h2>Datos de Producción</h2>
          <div className="stats-grid">
            {/* Tarjetas individuales leyendo valores directamente del estado 'stats' */}
            <div className="stat-card">
              <h3>Total</h3>
              <p className="stat-number cyan-text">{stats.total}</p>
            </div>
            <div className="stat-card">
              <h3>Buenos</h3>
              <p className="stat-number cyan-text">{stats.good}</p>
            </div>
            <div className="stat-card">
              <h3>Defectuosos</h3>
              <p className="stat-number cyan-text">{stats.defective}</p>
            </div>
            <div className="stat-card">
              <h3>Precisión</h3>
              <p className="stat-number cyan-text">{stats.accuracy}</p>
            </div>
            {/* Tarjeta de ancho completo para métricas más largas */}
            <div className="stat-card full-width">
              <h3>T. Promedio Procesamiento</h3>
              <p className="stat-number cyan-text">{stats.avgProcTime}</p>
            </div>
          </div>
        </div>

      </main>

      {/* --- BLOQUE INFERIOR (GRÁFICA Y TABLA) --- */}
      <section className="dashboard-grid-bottom">
        
        {/* GRÁFICA DE DONA (RECHARTS) */}
        <div className="panel chart-panel">
          <h2>Análisis de Producción</h2>
          <div className="chart-container">
            {/* ResponsiveContainer adapta la gráfica al ancho del div padre */}
            <ResponsiveContainer width="100%" height={200}>
              <PieChart>
                <Pie
                  data={dataProduccion}
                  innerRadius={50} // Crea el hueco en el centro (forma de dona)
                  outerRadius={75}
                  paddingAngle={5} // Separación entre rebanadas
                  dataKey="value"
                  stroke="none" // Quita el borde de las rebanadas
                >
                  {/* Mapeamos los colores correspondientes a cada celda (data) */}
                  {dataProduccion.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                {/* Tooltip estilizado para cuando el usuario pasa el mouse sobre la gráfica */}
                <Tooltip 
                  contentStyle={{ backgroundColor: '#1d1e2c', borderColor: '#00f2fe', color: '#fff', borderRadius: '8px' }} 
                  itemStyle={{ color: '#fff' }}
                />
                <Legend verticalAlign="bottom" height={36} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* TABLA DEL HISTORIAL DE DATOS */}
        <div className="panel history-panel">
          <h2>Historial de Inspecciones</h2>
          {/* Envoltorio para permitir scroll si la tabla excede el alto máximo */}
          <div className="table-wrapper">
            <table className="history-table">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Fecha</th>
                  <th>Hora</th>
                  <th>Clasificación</th>
                  <th>Confianza</th>
                  <th>T. Proceso</th>
                </tr>
              </thead>
              <tbody>
                {/* Condicional: Si hay historial mapeamos las filas, si no mostramos mensaje de vacío */}
                {history.length > 0 ? (
                  history.map((row) => (
                    <tr key={row.id}>
                      <td>{row.id}</td>
                      <td>{row.date}</td>
                      <td>{row.time}</td>
                      <td>
                        {/* Clases dinámicas dependiendo de si el producto es GOOD o DEFECTIVE */}
                        <span className={`badge ${row.result === 'GOOD' ? 'badge-good' : 'badge-bad'}`}>
                          {row.result}
                        </span>
                      </td>
                      <td>{row.confidence}</td>
                      <td>{row.procTime}</td>
                    </tr>
                  ))
                ) : (
                  <tr>
                    <td colSpan="6" style={{ textAlign: 'center', color: '#8e90a6' }}>
                      No hay registros de inspección.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </div>

      </section>

    </div>
  );
}

// Exportamos el componente para que index.js lo pueda montar en el DOM
export default App;