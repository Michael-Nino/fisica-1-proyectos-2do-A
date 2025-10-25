#include <SFML/Graphics.hpp>
#include <cmath>
#include <vector>
#include <string>
#include <sstream>
#include <iomanip>

enum Mode { MENU = 0, MRU = 1, MRUA = 2, CAIDA = 3, PARABOLICO = 4 };
static float deg2rad(float d) { return d * 3.14159265358979323846f / 180.0f; }

int main()
{
    const unsigned int WIN_W = 800;
    const unsigned int WIN_H = 480;
    const float PIXELS_PER_M = 10.0f; // 10 px = 1 m
    sf::RenderWindow window(sf::VideoMode(WIN_W, WIN_H), "Simulador de Cinematica (800x480) - 10 px = 1 m");
    window.setFramerateLimit(60);

    sf::RectangleShape background(sf::Vector2f((float)WIN_W, (float)WIN_H));
    background.setFillColor(sf::Color(18, 25, 40));
    float groundY = WIN_H * 0.80f;
    sf::RectangleShape ground(sf::Vector2f((float)WIN_W, 4.0f));
    ground.setPosition(0.0f, groundY);
    ground.setFillColor(sf::Color(150, 100, 50));


    sf::Font font;
    if (!font.loadFromFile("arial.ttf")) {

    }
    sf::Text title("", font, 20); title.setFillColor(sf::Color::White); title.setPosition(12.f, 8.f);
    sf::Text info("", font, 13); info.setFillColor(sf::Color::White); info.setPosition(12.f, 36.f);
    sf::Text footer("", font, 12); footer.setFillColor(sf::Color(200,200,200)); footer.setPosition(12.f, WIN_H - 26.f);


    sf::RectangleShape panel(sf::Vector2f(300.f, 200.f));
    panel.setPosition(WIN_W - 320.f, 12.f);
    panel.setFillColor(sf::Color(28,28,32,210));
    panel.setOutlineColor(sf::Color(200,200,200,170));
    panel.setOutlineThickness(1.0f);
    //CUADRO
    sf::Text panelTitle("Panel de datos (tiempo real)", font, 14);
    panelTitle.setFillColor(sf::Color::White);
    panelTitle.setPosition(panel.getPosition().x + 10.f, panel.getPosition().y + 8.f);

    sf::Text panelText("", font, 13);
    panelText.setFillColor(sf::Color::White);
    panelText.setPosition(panel.getPosition().x + 10.f, panel.getPosition().y + 34.f);

    sf::Text scaleText("", font, 12);
    scaleText.setFillColor(sf::Color(200,200,200));
    scaleText.setPosition(12.f, WIN_H - 46.f);
    std::ostringstream sscale; sscale << "Escala: " << (int)PIXELS_PER_M << " px = 1 m";
    scaleText.setString(sscale.str());

    sf::Text panelNote("Espacio: 1 pausa - 2 finaliza | D: instantaneo 3s | R: reset | M: menu", font, 11);
    panelNote.setFillColor(sf::Color(190,190,190));
    panelNote.setPosition(panel.getPosition().x + 10.f, panel.getPosition().y + panel.getSize().y - 28.f);

    //ESFERA
    sf::CircleShape obj(8.0f);
    obj.setOrigin(obj.getRadius(), obj.getRadius());
    obj.setFillColor(sf::Color::Red);

    // posiciones iniciales
    sf::Vector2f defaultStartPos(WIN_W * 0.10f, groundY - 10.0f);
    sf::Vector2f startPos = defaultStartPos;
    obj.setPosition(startPos);

    std::vector<sf::Vertex> trajectory;

    //VARIABLES
    Mode mode = MENU;
    bool running = false;
    bool paused = false;
    bool showFinal = false;
    float t = 0.0f;
    sf::Clock clock;


    float mru_v = 200.0f;
    float mrua_v0 = 50.0f;
    float mrua_a = 30.0f;
    float g = 98.0f;
    float par_v0 = 400.0f;
    float par_angle = 45.0f;
    float par_vx0 = 0.0f, par_vy0 = 0.0f;

    float flightTime = 0.0f;
    float maxHeightY = startPos.y;
    bool hasLanded = false;
    float mru_distance_final = 0.0f;
    float mrua_x_final = 0.0f, mrua_v_final = 0.0f;
    float caida_v_final = 0.0f, caida_altura_inicial = 0.0f;
    float par_range = 0.0f, par_v_final = 0.0f;

    int spacePressCount = 0;
    bool hasSnapshot = false;
    float snapshotTimer = 0.0f;
    const float SNAPSHOT_SHOW_TIME = 3.0f;
    std::string snapshotText;

   //AUXILIARES
    auto resetCommon = [&](bool keepMode=false){
        running = false; paused = false; showFinal = false;
        t = 0.0f; clock.restart();
        trajectory.clear();
        flightTime = 0.0f; maxHeightY = startPos.y; hasLanded = false;
        mru_distance_final = mrua_x_final = mrua_v_final = 0.0f;
        caida_v_final = par_range = par_v_final = 0.0f;
        spacePressCount = 0; hasSnapshot = false; snapshotTimer = 0.0f; snapshotText.clear();
        obj.setPosition(startPos);
    };

    auto enterModeMRU = [&](){ mode = MRU; startPos = defaultStartPos; resetCommon(); obj.setPosition(startPos); };
    auto enterModeMRUA = [&](){ mode = MRUA; startPos = defaultStartPos; resetCommon(); obj.setPosition(startPos); };
    auto enterModeCaida = [&](){ mode = CAIDA; startPos = sf::Vector2f(WIN_W * 0.10f, WIN_H * 0.12f); resetCommon(); obj.setPosition(startPos); caida_altura_inicial = startPos.y; };
    auto enterModeParab = [&](){ mode = PARABOLICO; startPos = defaultStartPos; resetCommon(); obj.setPosition(startPos); };

    auto startParabolico = [&](){
        float ang = deg2rad(par_angle);
        par_vx0 = par_v0 * std::cos(ang);
        par_vy0 = -par_v0 * std::sin(ang);
        running = true;
    };

    //TEX MENU
    std::string menuText =
        "SIMULADOR DE CINEMATICA\n\n"
        "1 -> MRU\n"
        "2 -> MRUA\n"
        "3 -> Caida libre (desde arriba)\n"
        "4 -> Movimiento Parabolico\n\n"
        "Usa las teclas indicadas en el panel.";


    while (window.isOpen()) {
        float dt = clock.restart().asSeconds();

        if (snapshotTimer > 0.0f) {
            snapshotTimer -= dt;
            if (snapshotTimer <= 0.0f) { hasSnapshot = false; snapshotTimer = 0.0f; snapshotText.clear(); }
        }

        // EVENTOS
        sf::Event event;
        while (window.pollEvent(event))
            {
            if (event.type == sf::Event::Closed) window.close();

            if (event.type == sf::Event::KeyPressed)
            {
                if (event.key.code == sf::Keyboard::M) { mode = MENU; startPos = defaultStartPos; resetCommon(); }
                else if (event.key.code == sf::Keyboard::Escape) window.close();
                else if (mode == MENU) {
                    if (event.key.code == sf::Keyboard::Num1) enterModeMRU();
                    else if (event.key.code == sf::Keyboard::Num2) enterModeMRUA();
                    else if (event.key.code == sf::Keyboard::Num3) enterModeCaida();
                    else if (event.key.code == sf::Keyboard::Num4) enterModeParab();
                } else {
                    // CONTROLES
                    if (event.key.code == sf::Keyboard::Space) {
                        if (!running) {
                            // INICIAR
                            if (mode == PARABOLICO) startParabolico();
                            else running = true;
                            paused = false; spacePressCount = 0; showFinal = false;
                        } else {
                            if (!paused) {
                                paused = true;
                                spacePressCount = 1;
                            } else {
                                spacePressCount++;
                                if (spacePressCount >= 2) {
                                    // FINALIZAR
                                    running = false; paused = false; hasLanded = true; flightTime = t; showFinal = true;
                                    if (mode == MRU) {
                                        float x = obj.getPosition().x; mru_distance_final = std::max(0.0f, x - startPos.x);
                                    } else if (mode == MRUA) {
                                        float x = obj.getPosition().x; mrua_x_final = std::max(0.0f, x - startPos.x);
                                        mrua_v_final = mrua_v0 + mrua_a * t;
                                    } else if (mode == CAIDA) {
                                        float vy_now = g * t; caida_v_final = vy_now;
                                        obj.setPosition(obj.getPosition().x, std::min(obj.getPosition().y, groundY));
                                    } else if (mode == PARABOLICO) {
                                        float x = obj.getPosition().x; par_range = std::max(0.0f, x - startPos.x);
                                        float vx_now = par_vx0; float vy_now = par_vy0 + g * t;
                                        par_v_final = std::sqrt(vx_now*vx_now + vy_now*vy_now);
                                        obj.setPosition(obj.getPosition().x, std::min(obj.getPosition().y, groundY));
                                    }
                                }
                            }
                        }
                    }
                    else if (event.key.code == sf::Keyboard::D) {

                        std::ostringstream ss; ss << std::fixed << std::setprecision(2);
                        ss << "--- SNAPSHOT ---\n"; ss << "t(s): " << t << "\n";
                        sf::Vector2f pos = obj.getPosition();
                        float x_m = (pos.x - startPos.x) / PIXELS_PER_M;
                        float y_m = (groundY - pos.y) / PIXELS_PER_M;
                        ss << "Pos(m): " << x_m << " , " << y_m << "\n";
                        if (mode == MRU) {
                            ss << "MRU v: " << (mru_v/PIXELS_PER_M) << " m/s\n";
                            ss << "Dist(m): " << x_m << " m\n";
                        } else if (mode == MRUA) {
                            float vnow_m = (mrua_v0 + mrua_a * t) / PIXELS_PER_M;
                            ss << "v0(m/s): " << (mrua_v0/PIXELS_PER_M) << " | a(m/s2): " << (mrua_a/PIXELS_PER_M) << "\n";
                            ss << "v ahora(m/s): " << vnow_m << "\n";
                        } else if (mode == CAIDA) {
                            float vnow_m = (g * t) / PIXELS_PER_M;
                            ss << "g(m/s2): " << (g/PIXELS_PER_M) << "\n";
                            ss << "v ahora(m/s): " << vnow_m << "\n";
                        } else if (mode == PARABOLICO) {
                            float vx_m = par_vx0 / PIXELS_PER_M;
                            float vy_m = (par_vy0 + g * t) / PIXELS_PER_M;
                            float vmag_m = std::sqrt(vx_m*vx_m + vy_m*vy_m);
                            ss << "v0(m/s): " << (par_v0/PIXELS_PER_M) << " | ang: " << par_angle << " deg\n";
                            ss << "Vx(m/s): " << vx_m << " | Vy(m/s): " << vy_m << "\n";
                            ss << "Vel(m/s): " << vmag_m << "\n";
                        }
                        snapshotText = ss.str(); hasSnapshot = true; snapshotTimer = SNAPSHOT_SHOW_TIME;
                    }
                    else if (event.key.code == sf::Keyboard::R)
                        {

                        if (mode == CAIDA) startPos = sf::Vector2f(WIN_W * 0.10f, WIN_H * 0.12f);
                        else startPos = defaultStartPos;
                        resetCommon(true); obj.setPosition(startPos);
                    }
                    else if (event.key.code == sf::Keyboard::Delete) { trajectory.clear();
                    }
                    else if (event.key.code == sf::Keyboard::Up) {
                        if (mode == MRU) mru_v += 10.0f;
                        else if (mode == MRUA) mrua_v0 += 10.0f;
                        else if (mode == CAIDA) g += 10.0f;
                        else if (mode == PARABOLICO) par_angle = std::min(89.0f, par_angle + 1.0f);
                    }
                    else if (event.key.code == sf::Keyboard::Down) {
                        if (mode == MRU) mru_v = std::max(0.0f, mru_v - 10.0f);
                        else if (mode == MRUA) mrua_v0 -= 10.0f;
                        else if (mode == CAIDA) g = std::max(0.0f, g - 10.0f);
                        else if (mode == PARABOLICO) par_angle = std::max(1.0f, par_angle - 1.0f);
                    }
                    else if (event.key.code == sf::Keyboard::Left) {
                        if (mode == MRUA) mrua_a -= 5.0f;
                        else if (mode == PARABOLICO) par_v0 = std::max(10.0f, par_v0 - 10.0f);
                        else if (mode == MRU) mru_v = std::max(0.0f, mru_v - 10.0f);
                    }
                    else if (event.key.code == sf::Keyboard::Right) {
                        if (mode == MRUA) mrua_a += 5.0f;
                        else if (mode == PARABOLICO) par_v0 += 10.0f;
                        else if (mode == MRU) mru_v += 10.0f;
                    }
                    else if (event.key.code == sf::Keyboard::Add || event.key.code == sf::Keyboard::Equal) {
                        g += 10.0f;
                    } else if (event.key.code == sf::Keyboard::Subtract) {
                        g = std::max(0.0f, g - 10.0f);
                    }
                }
            }
        }

        //Actualización física
        if (mode != MENU && running && !paused) {
            t += dt;

            if (mode == MRU) {
                float x = startPos.x + mru_v * t;
                float y = startPos.y;
                obj.setPosition(x, y);
                trajectory.emplace_back(sf::Vector2f(x, y), sf::Color::Yellow);

                if (x > WIN_W + 40.0f) {
                    running = false; hasLanded = true; flightTime = t; mru_distance_final = x - startPos.x; showFinal = true;
                }
            }
            else if (mode == MRUA) {
                float x = startPos.x + mrua_v0 * t + 0.5f * mrua_a * t * t;
                float y = startPos.y;
                float v_now = mrua_v0 + mrua_a * t;
                obj.setPosition(x, y);
                trajectory.emplace_back(sf::Vector2f(x, y), sf::Color::Yellow);

                if (x > WIN_W + 40.0f) {
                    running = false; hasLanded = true; flightTime = t; mrua_x_final = x - startPos.x; mrua_v_final = v_now; showFinal = true;
                }
            }
            else if (mode == CAIDA) {
                float x = startPos.x;
                float y = startPos.y + 0.5f * g * t * t;
                float vy_now = g * t;
                obj.setPosition(x, y);
                trajectory.emplace_back(sf::Vector2f(x, y), sf::Color::Yellow);
                if (y < maxHeightY) maxHeightY = y;
                if (y >= groundY) {
                    running = false; hasLanded = true; flightTime = t; caida_v_final = vy_now;
                    obj.setPosition(x, groundY); trajectory.emplace_back(sf::Vector2f(obj.getPosition()), sf::Color::Yellow); showFinal = true;
                }
            }
            else if (mode == PARABOLICO) {
                float x = startPos.x + par_vx0 * t;
                float y = startPos.y + par_vy0 * t + 0.5f * g * t * t;
                float vx_now = par_vx0; float vy_now = par_vy0 + g * t;
                float speed_now = std::sqrt(vx_now*vx_now + vy_now*vy_now);
                obj.setPosition(x, y);
                trajectory.emplace_back(sf::Vector2f(x, y), sf::Color::Yellow);
                if (y < maxHeightY) maxHeightY = y;
                if (y >= groundY) {
                    running = false; hasLanded = true; flightTime = t; par_range = std::max(0.0f, x - startPos.x);
                    par_v_final = speed_now; obj.setPosition(x, groundY); trajectory.emplace_back(sf::Vector2f(obj.getPosition()), sf::Color::Yellow); showFinal = true;
                }
            }
        }

        //CONVERTIR A UNI FISICAS
        std::ostringstream ss; ss << std::fixed << std::setprecision(2);

        if (mode == MENU) {
            title.setString("SIMULADOR DE CINEMATICA");
            info.setString(menuText);
            footer.setString("Esc: salir | 1-4: seleccionar | M: menu");
        } else {

            if (mode == MRU) title.setString("MRU - Movimiento Rectilineo Uniforme");
            else if (mode == MRUA) title.setString("MRUA - Movimiento Rectilineo Uniformemente Acelerado");
            else if (mode == CAIDA) title.setString("Caida libre (desde arriba)");
            else if (mode == PARABOLICO) title.setString("Movimiento Parabolico - Tiro");

            footer.setString("Flechas ajustar | Espacio 1 pausa/2 finaliza | D snapshot | R reset | M menu");

            ss << "t (s): " << t << "\n\n";

            if (mode == MRU) {
                sf::Vector2f pos = obj.getPosition();
                float x_m = (pos.x - startPos.x) / PIXELS_PER_M;
                ss << "MRU: x = x0 + v * t\n";
                ss << "v (m/s): " << (mru_v / PIXELS_PER_M) << "\n";
                ss << "Pos (m): " << x_m << "\n";
                if (showFinal) {
                    ss << "\n--- RESULTADOS FINALES ---\n";
                    ss << "Tiempo total (s): " << flightTime << "\n";
                    ss << "Distancia total (m): " << (mru_distance_final / PIXELS_PER_M) << "\n";
                }
            }
            else if (mode == MRUA) {
                sf::Vector2f pos = obj.getPosition();
                float x_m = (pos.x - startPos.x) / PIXELS_PER_M;
                float v_now_m = (mrua_v0 + mrua_a * t) / PIXELS_PER_M;
                ss << "MRUA: x = x0 + v0*t + 0.5*a*t^2\n";
                ss << "v0 (m/s): " << (mrua_v0 / PIXELS_PER_M) << " | a (m/s2): " << (mrua_a / PIXELS_PER_M) << "\n";
                ss << "Pos (m): " << x_m << "\n";
                ss << "Vel inst (m/s): " << v_now_m << "\n";
                if (showFinal) {
                    ss << "\n--- RESULTADOS FINALES ---\n";
                    ss << "Tiempo total (s): " << flightTime << "\n";
                    ss << "Distancia total (m): " << (mrua_x_final / PIXELS_PER_M) << "\n";
                    ss << "Vel final (m/s): " << (mrua_v_final / PIXELS_PER_M) << "\n";
                }
            }
            else if (mode == CAIDA) {
                sf::Vector2f pos = obj.getPosition();
                float y_m = (groundY - pos.y) / PIXELS_PER_M; // altura sobre suelo (m)
                float vy_now_m = (g * t) / PIXELS_PER_M;
                ss << "Caida libre: y = y0 + 0.5*g*t^2\n";
                ss << "g (m/s2): " << (g / PIXELS_PER_M) << "\n";
                ss << "Altura actual (m): " << y_m << "\n";
                ss << "Vel inst (m/s): " << vy_now_m << "\n";
                if (showFinal) {
                    ss << "\n--- RESULTADOS FINALES ---\n";
                    ss << "Tiempo caida (s): " << flightTime << "\n";
                    ss << "Vel impacto (m/s): " << (caida_v_final / PIXELS_PER_M) << "\n";
                    ss << "Altura maxima (m): " << ((caida_altura_inicial - maxHeightY) / PIXELS_PER_M) << "\n";
                }
            }
            else if (mode == PARABOLICO) {
                sf::Vector2f pos = obj.getPosition();
                float x_m = (pos.x - startPos.x) / PIXELS_PER_M;
                float y_m = (groundY - pos.y) / PIXELS_PER_M;
                float vx_m = (par_vx0) / PIXELS_PER_M;
                float vy_m = (par_vy0 + g * t) / PIXELS_PER_M;
                float speed_m = std::sqrt(vx_m*vx_m + vy_m*vy_m);
                ss << "Parabolico:\n";
                ss << "v0 (m/s): " << (par_v0 / PIXELS_PER_M) << " | ang: " << par_angle << " deg\n";
                ss << "Pos (m): " << x_m << " , altura: " << y_m << " m\n";
                ss << "Vx (m/s): " << vx_m << " | Vy (m/s): " << vy_m << "\n";
                ss << "Vel inst (m/s): " << speed_m << "\n";
                if (showFinal) {
                    ss << "\n--- RESULTADOS FINALES ---\n";
                    ss << "Tiempo vuelo (s): " << flightTime << "\n";
                    ss << "Alcance (m): " << (par_range / PIXELS_PER_M) << "\n";
                    ss << "Vel impacto (m/s): " << (par_v_final / PIXELS_PER_M) << "\n";
                    ss << "Altura maxima (m): " << ((startPos.y - maxHeightY) / PIXELS_PER_M) << "\n";
                }
            }
        }

        panelText.setString(ss.str());

        //MOSTRADO
        window.clear();
        window.draw(background);
        window.draw(ground);

        // TRAYECTORIA
        if (!trajectory.empty()) {
            sf::VertexArray va(sf::Points, trajectory.size());
            for (size_t i = 0; i < trajectory.size(); ++i) va[i] = trajectory[i];
            window.draw(va);
        }

        if (mode != MENU) window.draw(obj);

        if (mode == MENU) {
            title.setString("SIMULADOR DE CINEMATICA");
            info.setString(menuText);
            window.draw(title);
            window.draw(info);
            footer.setString("Esc: salir | 1-4 seleccionar | M: menu");
            window.draw(footer);
        } else {
            window.draw(title);
            window.draw(panel);
            window.draw(panelTitle);
            window.draw(panelText);
            window.draw(panelNote);
            window.draw(footer);

            if (hasSnapshot) {
                sf::Text snap(snapshotText, font, 12);
                snap.setFillColor(sf::Color(240,240,160));
                snap.setPosition(panel.getPosition().x + 10.f, panel.getPosition().y + panel.getSize().y + 6.f);
                window.draw(snap);
            }
        }

        //MOSTRAR ESCALA
        window.draw(scaleText);

        window.display();
    }

    return 0;
}