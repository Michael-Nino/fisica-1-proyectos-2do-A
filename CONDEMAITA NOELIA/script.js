// Tab Navigation
const tabButtons = document.querySelectorAll('.tab-btn');
const tabContents = document.querySelectorAll('.tab-content');

tabButtons.forEach(button => {
    button.addEventListener('click', () => {
        const tabId = button.getAttribute('data-tab');
        
        // Remove active class from all buttons and contents
        tabButtons.forEach(btn => btn.classList.remove('active'));
        tabContents.forEach(content => content.classList.remove('active'));
        
        // Add active class to clicked button and corresponding content
        button.classList.add('active');
        document.getElementById(tabId).classList.add('active');
    });
});

// Aircraft Data
const aircraftData = {
    boeing: {
        name: 'Boeing 747-400',
        cd: 0.031,
        velocity: 913 / 3.6, // km/h to m/s
        area: 541.1,
        density: 0.413 // at cruise altitude (10,000m)
    },
    airbus: {
        name: 'Airbus A380',
        cd: 0.027,
        velocity: 903 / 3.6,
        area: 845,
        density: 0.413
    },
    fighter: {
        name: 'F-22 Raptor',
        cd: 0.021,
        velocity: 2410 / 3.6,
        area: 78.04,
        density: 0.413
    }
};

// Car Data
const carData = {
    f1: {
        name: 'F1 Red Bull RB19',
        cd: 0.75,
        cl: -3.5, // downforce coefficient
        velocity: 250 / 3.6, // 250 km/h
        area: 1.5,
        density: 1.225
    },
    tesla: {
        name: 'Tesla Model S',
        cd: 0.208,
        velocity: 100 / 3.6,
        area: 2.34,
        density: 1.225
    },
    bugatti: {
        name: 'Bugatti Chiron',
        cd: 0.36,
        velocity: 400 / 3.6,
        area: 2.07,
        density: 1.225
    }
};

// Cycling Data
const cyclingData = {
    upright: {
        name: 'Posición Erguida',
        cda: 0.69, // Cd * Area
        velocity: 30 / 3.6,
        density: 1.225,
        crr: 0.005, // coeficiente de rodadura
        mass: 85 // kg (ciclista + bici)
    },
    aero: {
        name: 'Posición Aerodinámica',
        cda: 0.317,
        velocity: 40 / 3.6,
        density: 1.225,
        crr: 0.004,
        mass: 85
    },
    tt: {
        name: 'Contrarreloj (TT)',
        cda: 0.224,
        velocity: 50 / 3.6,
        density: 1.225,
        crr: 0.003,
        mass: 82
    }
};

// Building Data
const buildingData = {
    burj: {
        name: 'Burj Khalifa',
        cd: 1.2,
        height: 828,
        width: 100, // approximate average width
        velocity: 55, // design wind speed m/s
        density: 1.225
    },
    square: {
        name: 'Edificio Cuadrado',
        cd: 2.0,
        height: 200,
        width: 40,
        velocity: 100 / 3.6, // 100 km/h
        density: 1.225
    },
    gherkin: {
        name: 'The Gherkin',
        cd: 0.8,
        height: 180,
        width: 50,
        velocity: 100 / 3.6,
        density: 1.225
    }
};

// Animal Data
const animalData = {
    falcon: {
        name: 'Halcón Peregrino',
        cd: 0.17,
        velocity: 389 / 3.6, // 389 km/h to m/s
        area: 0.008, // m² frontal area in dive
        mass: 1.0, // kg average
        density: 1.225,
        medium: 'aire'
    },
    tuna: {
        name: 'Atún de Aleta Azul',
        cd: 0.006,
        velocity: 75 / 3.6, // 75 km/h to m/s
        area: 0.15, // m²
        mass: 400, // kg average
        density: 1025, // agua de mar
        medium: 'agua'
    },
    cheetah: {
        name: 'Guepardo',
        cd: 0.78,
        velocity: 120 / 3.6, // 120 km/h to m/s
        area: 0.18, // m²
        mass: 55, // kg average
        density: 1.225,
        medium: 'aire'
    },
    dolphin: {
        name: 'Delfín Mular',
        cd: 0.0048,
        velocity: 35 / 3.6, // 35 km/h to m/s
        area: 0.12, // m²
        mass: 400, // kg average
        density: 1025, // agua de mar
        medium: 'agua'
    }
};

// Calculate Drag Force
function calculateDragForce(density, velocity, cd, area) {
    return 0.5 * density * Math.pow(velocity, 2) * cd * area;
}

// Calculate Aircraft/Vehicle Drag
function calculateDrag(type) {
    let data;
    let resultElement;
    
    if (aircraftData[type]) {
        data = aircraftData[type];
        resultElement = document.getElementById(`${type}-result`);
    } else if (carData[type]) {
        data = carData[type];
        resultElement = document.getElementById(`${type}-result`);
    }
    
    const drag = calculateDragForce(data.density, data.velocity, data.cd, data.area);
    const velocityKmh = (data.velocity * 3.6).toFixed(0);
    const power = (drag * data.velocity / 1000).toFixed(0); // kW
    
    resultElement.innerHTML = `
        <h4>Resultados para ${data.name}</h4>
        <p><strong>Velocidad:</strong> ${velocityKmh} km/h (${data.velocity.toFixed(2)} m/s)</p>
        <p><strong>Fuerza de Arrastre:</strong> ${drag.toFixed(0)} N (${(drag/1000).toFixed(2)} kN)</p>
        <p><strong>Potencia requerida para vencer arrastre:</strong> ${power} kW (${(power * 1.34).toFixed(0)} HP)</p>
        <p><strong>Equivalente en peso:</strong> ${(drag/9.81).toFixed(0)} kg</p>
    `;
    
    resultElement.classList.add('show');
}

// Calculate Downforce for F1
function calculateDownforce(type) {
    const data = carData[type];
    const resultElement = document.getElementById(`${type}-result`);
    
    const drag = calculateDragForce(data.density, data.velocity, data.cd, data.area);
    const downforce = calculateDragForce(data.density, data.velocity, Math.abs(data.cl), data.area);
    const velocityKmh = (data.velocity * 3.6).toFixed(0);
    
    // Calculate at different speeds
    const v250 = 250 / 3.6;
    const v300 = 300 / 3.6;
    const downforce250 = calculateDragForce(data.density, v250, Math.abs(data.cl), data.area);
    const downforce300 = calculateDragForce(data.density, v300, Math.abs(data.cl), data.area);
    
    resultElement.innerHTML = `
        <h4>Resultados para ${data.name}</h4>
        <p><strong>Velocidad:</strong> ${velocityKmh} km/h</p>
        <p><strong>Fuerza de Arrastre:</strong> ${drag.toFixed(0)} N</p>
        <p><strong>Downforce Total:</strong> ${downforce.toFixed(0)} N (${(downforce/9.81).toFixed(0)} kg)</p>
        <p><strong>Downforce a 250 km/h:</strong> ${(downforce250/9.81).toFixed(0)} kg</p>
        <p><strong>Downforce a 300 km/h:</strong> ${(downforce300/9.81).toFixed(0)} kg</p>
        <p><strong>Relación L/D:</strong> ${(Math.abs(data.cl)/data.cd).toFixed(2)}:1</p>
        <p style="color: var(--accent-color); margin-top: 1rem;">💡 El downforce permite que el auto tome curvas a velocidades imposibles para un auto normal.</p>
    `;
    
    resultElement.classList.add('show');
}

// Calculate Cycling Power
function calculateCycling(type) {
    const data = cyclingData[type];
    const resultElement = document.getElementById(`${type}-result`);
    
    const velocityKmh = (data.velocity * 3.6).toFixed(1);
    
    // Aerodynamic drag power
    const dragForce = 0.5 * data.density * Math.pow(data.velocity, 2) * data.cda;
    const powerAero = dragForce * data.velocity; // Watts
    
    // Rolling resistance power
    const rollingForce = data.crr * data.mass * 9.81;
    const powerRolling = rollingForce * data.velocity;
    
    // Total power
    const powerTotal = powerAero + powerRolling;
    
    // Calculate at different speeds
    const speeds = [30, 35, 40, 45, 50];
    const powers = speeds.map(speed => {
        const v = speed / 3.6;
        const pAero = 0.5 * data.density * Math.pow(v, 3) * data.cda;
        const pRoll = data.crr * data.mass * 9.81 * v;
        return { speed, power: (pAero + pRoll).toFixed(0) };
    });
    
    resultElement.innerHTML = `
        <h4>Resultados para ${data.name}</h4>
        <p><strong>Velocidad:</strong> ${velocityKmh} km/h</p>
        <p><strong>CdA:</strong> ${data.cda} m²</p>
        <p><strong>Potencia aerodinámica:</strong> ${powerAero.toFixed(0)} W (${(powerAero/powerTotal*100).toFixed(0)}%)</p>
        <p><strong>Potencia por rodadura:</strong> ${powerRolling.toFixed(0)} W (${(powerRolling/powerTotal*100).toFixed(0)}%)</p>
        <p><strong>Potencia Total Requerida:</strong> ${powerTotal.toFixed(0)} W</p>
        <div style="margin-top: 1rem; padding: 1rem; background: rgba(6, 182, 212, 0.05); border-radius: 4px;">
            <strong>Potencia a diferentes velocidades:</strong><br>
            ${powers.map(p => `${p.speed} km/h: ${p.power} W`).join('<br>')}
        </div>
    `;
    
    resultElement.classList.add('show');
}

// Calculate Wind Force on Buildings
function calculateWindForce(type) {
    const data = buildingData[type];
    const resultElement = document.getElementById(`${type}-result`);
    
    const area = data.height * data.width;
    const force = calculateDragForce(data.density, data.velocity, data.cd, area);
    const velocityKmh = (data.velocity * 3.6).toFixed(0);
    const pressure = force / area; // Pascals
    
    // Calculate at different wind speeds
    const winds = [50, 80, 100, 120, 150];
    const forces = winds.map(windKmh => {
        const windMs = windKmh / 3.6;
        const f = calculateDragForce(data.density, windMs, data.cd, area);
        return { wind: windKmh, force: (f/1000).toFixed(0) };
    });
    
    resultElement.innerHTML = `
        <h4>Resultados para ${data.name}</h4>
        <p><strong>Altura:</strong> ${data.height} m</p>
        <p><strong>Área Frontal:</strong> ${area.toFixed(0)} m²</p>
        <p><strong>Velocidad del Viento:</strong> ${velocityKmh} km/h (${data.velocity.toFixed(1)} m/s)</p>
        <p><strong>Coeficiente de Arrastre:</strong> ${data.cd}</p>
        <p><strong>Fuerza Lateral Total:</strong> ${(force/1000).toFixed(0)} kN</p>
        <p><strong>Presión sobre la fachada:</strong> ${pressure.toFixed(0)} Pa (${(pressure/1000).toFixed(2)} kPa)</p>
        <div style="margin-top: 1rem; padding: 1rem; background: rgba(124, 58, 237, 0.05); border-radius: 4px;">
            <strong>Fuerza a diferentes velocidades de viento:</strong><br>
            ${forces.map(f => `${f.wind} km/h: ${f.force} kN`).join('<br>')}
        </div>
    `;
    
    resultElement.classList.add('show');
}

// Calculate Animal Aerodynamics/Hydrodynamics
function calculateAnimal(type) {
    const data = animalData[type];
    const resultElement = document.getElementById(`${type}-result`);
    
    const drag = calculateDragForce(data.density, data.velocity, data.cd, data.area);
    const velocityKmh = (data.velocity * 3.6).toFixed(1);
    const power = (drag * data.velocity).toFixed(0); // Watts
    
    // Calculate at different speeds
    const speeds = type === 'falcon' ? [200, 250, 300, 350, 389] : 
                   type === 'tuna' ? [30, 40, 50, 60, 75] :
                   type === 'cheetah' ? [60, 80, 100, 110, 120] :
                   [20, 25, 30, 35]; // dolphin
    
    const speedResults = speeds.map(speedKmh => {
        const v = speedKmh / 3.6;
        const d = calculateDragForce(data.density, v, data.cd, data.area);
        const p = d * v;
        return { speed: speedKmh, drag: d.toFixed(2), power: p.toFixed(0) };
    });
    
    // Reynolds number calculation
    const viscosity = data.medium === 'agua' ? 0.00089 : 0.0000181; // Pa·s
    const length = type === 'falcon' ? 0.5 : 
                   type === 'tuna' ? 3.0 :
                   type === 'cheetah' ? 1.3 :
                   3.0; // dolphin
    const reynolds = (data.density * data.velocity * length / viscosity).toExponential(2);
    
    // Energy efficiency
    const energyPerMeter = (drag / data.mass).toFixed(3); // N/kg per meter
    
    resultElement.innerHTML = `
        <h4>Resultados para ${data.name}</h4>
        <p><strong>Medio:</strong> ${data.medium === 'agua' ? 'Agua (ρ = 1025 kg/m³)' : 'Aire (ρ = 1.225 kg/m³)'}</p>
        <p><strong>Velocidad:</strong> ${velocityKmh} km/h (${data.velocity.toFixed(2)} m/s)</p>
        <p><strong>Coeficiente de Arrastre (Cd):</strong> ${data.cd}</p>
        <p><strong>Fuerza de Arrastre:</strong> ${drag.toFixed(2)} N</p>
        <p><strong>Potencia requerida:</strong> ${power} W (${(power/745.7).toFixed(2)} HP)</p>
        <p><strong>Energía por unidad de masa:</strong> ${energyPerMeter} N/kg</p>
        <p><strong>Número de Reynolds:</strong> ${reynolds}</p>
        
        <div style="margin-top: 1rem; padding: 1rem; background: rgba(16, 185, 129, 0.05); border-radius: 4px;">
            <strong>📊 Arrastre y Potencia a diferentes velocidades:</strong><br>
            <div style="margin-top: 0.5rem; font-family: monospace; font-size: 0.85rem;">
                ${speedResults.map(r => `
                    <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0.5rem; margin: 0.3rem 0;">
                        <span>${r.speed} km/h</span>
                        <span>${r.drag} N</span>
                        <span>${r.power} W</span>
                    </div>
                `).join('')}
            </div>
        </div>
        
        <div style="margin-top: 1rem; padding: 1rem; background: rgba(6, 182, 212, 0.05); border-radius: 4px;">
            <strong>🧬 Adaptaciones Evolutivas:</strong>
            ${type === 'falcon' ? `
                <p style="margin-top: 0.5rem; color: var(--text-secondary); font-size: 0.9rem;">
                • Alas plegadas en forma de bala<br>
                • Fosas nasales con deflectores de aire<br>
                • Membrana nictitante para proteger ojos<br>
                • Huesos huecos (peso reducido 40%)
                </p>
            ` : type === 'tuna' ? `
                <p style="margin-top: 0.5rem; color: var(--text-secondary); font-size: 0.9rem;">
                • Forma fusiforme perfecta (mínimo Cd)<br>
                • Piel con escamas microscópicas<br>
                • Aleta caudal semi-lunar (máxima propulsión)<br>
                • Sistema vascular contra-corriente (termorregulación)
                </p>
            ` : type === 'cheetah' ? `
                <p style="margin-top: 0.5rem; color: var(--text-secondary); font-size: 0.9rem;">
                • Columna vertebral ultra-flexible (zancadas de 7m)<br>
                • Cola como timón y estabilizador<br>
                • Garras semi-retráctiles (tracción)<br>
                • Cuerpo esbelto y cabeza pequeña (aerodinámico)
                </p>
            ` : `
                <p style="margin-top: 0.5rem; color: var(--text-secondary); font-size: 0.9rem;">
                • Piel que se deforma (flujo laminar)<br>
                • Aleta caudal horizontal (propulsión eficiente)<br>
                • Forma hidrodinámica perfecta<br>
                • Grasa subcutánea reduce fricción
                </p>
            `}
        </div>
        
        <p style="margin-top: 1rem; color: var(--accent-color); font-size: 0.9rem;">
            ${type === 'falcon' ? '🦅 El animal más rápido del planeta' :
              type === 'tuna' ? '🐟 Cd más bajo de cualquier pez conocido' :
              type === 'cheetah' ? '🐆 Mamífero terrestre más rápido' :
              '🐬 Uno de los nadadores más eficientes'}
        </p>
    `;
    
    resultElement.classList.add('show');
}

// Custom Drag Calculator
function calculateCustomDrag() {
    const density = parseFloat(document.getElementById('density').value);
    const velocity = parseFloat(document.getElementById('velocity').value);
    const cd = parseFloat(document.getElementById('cd').value);
    const area = parseFloat(document.getElementById('area').value);
    
    if (isNaN(density) || isNaN(velocity) || isNaN(cd) || isNaN(area)) {
        alert('Por favor, ingrese valores válidos en todos los campos.');
        return;
    }
    
    const drag = calculateDragForce(density, velocity, cd, area);
    const power = drag * velocity / 1000; // kW
    const velocityKmh = (velocity * 3.6).toFixed(1);
    
    // Calculate drag at different speeds
    const speeds = [20, 30, 40, 50, 60, 70, 80, 90, 100];
    const speedResults = speeds.map(speedKmh => {
        const v = speedKmh / 3.6;
        const d = calculateDragForce(density, v, cd, area);
        const p = d * v / 1000;
        return { speed: speedKmh, drag: d.toFixed(0), power: p.toFixed(1) };
    });
    
    const resultElement = document.getElementById('custom-result');
    resultElement.innerHTML = `
        <h4>📊 Resultados del Cálculo</h4>
        <p><strong>Velocidad:</strong> ${velocityKmh} km/h (${velocity.toFixed(2)} m/s)</p>
        <p><strong>Fuerza de Arrastre:</strong> ${drag.toFixed(2)} N (${(drag/1000).toFixed(3)} kN)</p>
        <p><strong>Potencia requerida:</strong> ${power.toFixed(2)} kW (${(power * 1.34).toFixed(2)} HP)</p>
        <p><strong>Equivalente en peso:</strong> ${(drag/9.81).toFixed(2)} kg</p>
        <p><strong>Presión dinámica (q):</strong> ${(0.5 * density * velocity * velocity).toFixed(2)} Pa</p>
        
        <div style="margin-top: 1.5rem; padding: 1rem; background: rgba(6, 182, 212, 0.05); border-radius: 4px;">
            <strong>📈 Arrastre y Potencia a diferentes velocidades:</strong><br>
            <div style="margin-top: 0.5rem; font-family: monospace; font-size: 0.9rem;">
                <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0.5rem; margin-top: 0.5rem;">
                    <strong>Velocidad</strong>
                    <strong>Arrastre</strong>
                    <strong>Potencia</strong>
                    ${speedResults.map(r => `
                        <span>${r.speed} km/h</span>
                        <span>${r.drag} N</span>
                        <span>${r.power} kW</span>
                    `).join('')}
                </div>
            </div>
        </div>
        
        <p style="margin-top: 1rem; color: var(--text-secondary); font-size: 0.9rem;">
            💡 Nota: La potencia necesaria aumenta con el cubo de la velocidad (v³)
        </p>
    `;
    
    resultElement.classList.add('show');
}

// Reynolds Number Calculator
function calculateReynolds() {
    const density = parseFloat(document.getElementById('re-density').value);
    const velocity = parseFloat(document.getElementById('re-velocity').value);
    const length = parseFloat(document.getElementById('re-length').value);
    const viscosity = parseFloat(document.getElementById('re-viscosity').value);
    
    if (isNaN(density) || isNaN(velocity) || isNaN(length) || isNaN(viscosity)) {
        alert('Por favor, ingrese valores válidos en todos los campos.');
        return;
    }
    
    const reynolds = (density * velocity * length) / viscosity;
    const velocityKmh = (velocity * 3.6).toFixed(1);
    
    let flowType = '';
    let flowDescription = '';
    
    if (reynolds < 2300) {
        flowType = 'Laminar';
        flowDescription = 'Flujo suave y ordenado en capas paralelas. Bajo arrastre.';
    } else if (reynolds < 4000) {
        flowType = 'Transición';
        flowDescription = 'Flujo en transición entre laminar y turbulento. Inestable.';
    } else {
        flowType = 'Turbulento';
        flowDescription = 'Flujo caótico con remolinos. Alto arrastre pero mejor mezcla.';
    }
    
    const resultElement = document.getElementById('reynolds-result');
    resultElement.innerHTML = `
        <h4>📊 Resultados del Número de Reynolds</h4>
        <p><strong>Número de Reynolds (Re):</strong> ${reynolds.toExponential(3)}</p>
        <p><strong>Re (formato decimal):</strong> ${reynolds.toFixed(0)}</p>
        <p><strong>Velocidad:</strong> ${velocityKmh} km/h (${velocity.toFixed(2)} m/s)</p>
        <p><strong>Longitud característica:</strong> ${length} m</p>
        <div style="margin-top: 1rem; padding: 1rem; background: rgba(124, 58, 237, 0.1); border-radius: 4px; border-left: 4px solid var(--secondary-color);">
            <p><strong>Tipo de Flujo:</strong> <span style="color: var(--accent-color); font-size: 1.2rem;">${flowType}</span></p>
            <p style="margin-top: 0.5rem;">${flowDescription}</p>
        </div>
        
        <div style="margin-top: 1rem; padding: 1rem; background: rgba(6, 182, 212, 0.05); border-radius: 4px;">
            <strong>Ejemplos de Re en aplicaciones reales:</strong><br>
            <ul style="list-style-position: inside; margin-top: 0.5rem; color: var(--text-secondary);">
                <li>Bacteria en agua: Re ≈ 10⁻⁴ (Laminar)</li>
                <li>Pez pequeño: Re ≈ 10³ (Transición)</li>
                <li>Auto a 100 km/h: Re ≈ 10⁷ (Turbulento)</li>
                <li>Avión comercial: Re ≈ 10⁸ (Turbulento)</li>
                <li>Submarino: Re ≈ 10⁹ (Turbulento)</li>
            </ul>
        </div>
    `;
    
    resultElement.classList.add('show');
}

// Add some visual effects
document.addEventListener('DOMContentLoaded', () => {
    // Animate cards on scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '0';
                entry.target.style.transform = 'translateY(20px)';
                
                setTimeout(() => {
                    entry.target.style.transition = 'all 0.5s ease';
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }, 100);
                
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    document.querySelectorAll('.card').forEach(card => {
        observer.observe(card);
    });
    
    // Add particle effect to header (optional enhancement)
    createParticles();
});

// Simple particle effect for visual appeal
function createParticles() {
    const header = document.querySelector('header');
    const particleCount = 20;
    
    for (let i = 0; i < particleCount; i++) {
        const particle = document.createElement('div');
        particle.style.position = 'absolute';
        particle.style.width = '2px';
        particle.style.height = '2px';
        particle.style.background = 'rgba(6, 182, 212, 0.3)';
        particle.style.borderRadius = '50%';
        particle.style.left = Math.random() * 100 + '%';
        particle.style.top = Math.random() * 100 + '%';
        particle.style.animation = `float ${3 + Math.random() * 4}s ease-in-out infinite`;
        particle.style.animationDelay = Math.random() * 2 + 's';
        
        header.style.position = 'relative';
        header.style.overflow = 'hidden';
        header.appendChild(particle);
    }
}

// Add keyboard shortcuts
document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey) {
        const tabs = ['aviation', 'racing', 'cycling', 'animals', 'buildings', 'calculator'];
        const currentTab = document.querySelector('.tab-content.active').id;
        const currentIndex = tabs.indexOf(currentTab);
        
        if (e.key === 'ArrowRight') {
            e.preventDefault();
            const nextIndex = (currentIndex + 1) % tabs.length;
            document.querySelector(`[data-tab="${tabs[nextIndex]}"]`).click();
        } else if (e.key === 'ArrowLeft') {
            e.preventDefault();
            const prevIndex = (currentIndex - 1 + tabs.length) % tabs.length;
            document.querySelector(`[data-tab="${tabs[prevIndex]}"]`).click();
        }
    }
});

console.log('🌬️ Aplicación de Aerodinámica cargada correctamente');
console.log('💡 Usa Ctrl/Cmd + Flechas para navegar entre pestañas');
console.log('🦅 Nueva sección de Animales añadida con datos reales');