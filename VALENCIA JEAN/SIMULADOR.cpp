#include <iostream>
#include <cmath>
using namespace std;
struct Vec2 {
double x, y;
Vec2(double a=0,double b=0):x(a),y(b){}
Vec2 operator+(const Vec2&o)const{return Vec2(x+o.x,y+o.y);}
Vec2 operator*(double s) const { return Vec2(x * s, y * s); }
};
void proyectil(double v0,double ang,double dt){
double g=9.81, rad=ang*M_PI/180;
Vec2 pos(0,0), vel(v0*cos(rad),v0*sin(rad));
cout<<"=== Movimiento de proyectil ===\n";
while(pos.y>=0){
cout<<"x="<<pos.x<<"\ty="<<pos.y<<"\tvx="<<vel.x<<"\tvy="<<vel.y<<"\n";
pos=pos+vel*dt;
vel.y-=g*dt;
}
}
void dinamica(double m,double F,double t,double dt){
cout<<"=== Dinamica: F = m*a ===\n";
double a=F/m, v=0, x=0;
for(double ti=0; ti<=t; ti+=dt){
cout<<"t="<<ti<<"\tx="<<x<<"\tv="<<v<<"\ta="<<a<<"\n";
v+=a*dt; x+=v*dt;
}
}
void estaticos(){
cout<<"=== Estatica de Vectores ===\n";
Vec2 F1(30,10), F2(-12,25);
Vec2 R = F1+F2, F3 = R*(-1);
cout<<"F1=("<<F1.x<<","<<F1.y<<") F2=("<<F2.x<<","<<F2.y<<")\n";
cout<<"F3 equilibrio=("<<F3.x<<","<<F3.y<<")\n";
}
int main(){
proyectil(25,42,0.05);
dinamica(2,10,2,0.05);
estaticos();
}