Texture2D plate : register(t0);
SamplerState s_rkMap : register(s0);
float4 u_stage; // layer, region, time, pan
float4 u_climb;
float4 main(float4 pos:SV_POSITION,float2 uv:TEXCOORD0,float3 n:TEXCOORD1,float3 world:TEXCOORD2):SV_TARGET {
    float kind=u_stage.x, region=u_stage.y, night=region==1?1:0, t=u_stage.z;
    if(kind<.5){
        float2 at=uv*float2(.814,.915)+float2(.186*saturate(u_stage.w),.003+.079*(1-u_climb.x));
        float2 dp=float2(.00115,.0023);
        float3 col=0;
        [unroll] for(int i=-1;i<=1;i++) [unroll] for(int j=-1;j<=1;j++)
            col+=plate.Sample(s_rkMap,at+float2(i,j)*dp).rgb/9;
        float vapor=smoothstep(.27,.77,uv.y);
        col=lerp(col,lerp(float3(.99,.89,.77),float3(.67,.77,1),night),vapor*.32+.064);
        float beam=uv.x+uv.y*.52;
        float rays=pow(abs(sin(beam*11+t*.055)*cos(beam*16)),4);
        col+=float3(.99,.87,.59)*(.053+.09*rays)*(1-night*.6);
        return float4(col,1);
    }
    float2 p=uv;
    if(kind<2.5)p=float2((abs(n.x)>.8?world.z:world.x)/256,uv.y);
    else if(kind<3.5)p.x=world.x/384;
    else if(kind>5.5 && kind<6.5)p=(float2(9,5)+uv)*float2(.1,.05);
    float4 tex=plate.Sample(s_rkMap,p);
    if(kind>6.5) return float4(1,.89,.58,saturate(tex.a*.65+tex.a*tex.a*tex.a*.5));
    clip(tex.a-.46);
    if(kind>5.5) return float4(tex.rgb,1);
    if (kind>2.5 && kind<3.5) clip(.53+.055*sin(world.x*.12)+.028*cos(world.x*.55)-uv.y);
    float3 rgb=tex.rgb;
    if(kind<1.5){
        float dapples=sin(world.x*.073+world.z*.04+t*.3)*sin(world.x*.041-world.z*.035);
        rgb*=.94+.24*dapples;
        rgb+=.11*pow(saturate(1-abs(uv.y-.5)*2),2);
    }else if(kind<2.5){
        rgb*=1-.56*uv.y;
        rgb+=float3(.18,.13,.05)*exp(-17*uv.y);
    }else{
        rgb=lerp(rgb,float3(.66,.83,.88),kind<3.5?.17:.055);
    }
    float lum=dot(rgb,float3(.24,.62,.14));
    bool leaf=kind>2.5 && tex.g>tex.r*.95;
    if(region==2){
        if(leaf)rgb=lerp(float3(.32,.09,.28),float3(1.5,1.1,1.24),lum);
        else rgb*=float3(1.02,.88,.92);
    }else if(region==3){
        if(leaf)rgb=rgb*float3(.67,1.14,1.15)+float3(0,.03,.09);
        else rgb=lerp(rgb,float3(.43,.74,.86)*lum*1.41,.45);
    }else if(region==4){
        if(leaf)rgb=lerp(float3(.09,.24,.46),float3(1.1,1.27,1.32),smoothstep(.12,.72,lum));
        else rgb=float3(.83,1.1,1.25)*lum+float3(.03,.07,.14);
    }else if(region==5){
        if(leaf)rgb=float3(.16,.04,.12)+float3(1.44,.69,.18)*lum;
        else rgb=rgb*float3(.91,.66,.62)+float3(.07,.02,.07);
    }
    return float4(lerp(rgb,rgb*float3(.64,.76,1.07)+float3(.06,.065,.19),night),1);
}
