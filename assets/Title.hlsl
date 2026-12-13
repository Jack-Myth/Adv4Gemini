Texture2D sky : register(t0);
SamplerState s_rkMap : register(s0);
float4 u_time;

float4 main(float4 pos:SV_POSITION,float2 uv:TEXCOORD0,float3 n:TEXCOORD1,float3 world:TEXCOORD2):SV_TARGET {
    float t=u_time.x;
    float2 p=uv*float2(.90,.99)+float2(.007+.006*sin(.15*t),.005);
    // Reflections ripple only below the distant shoreline.
    p.x+=smoothstep(.76,.9,p.y)*(.0018*sin(p.y*260+t*2)+.0008*sin(p.y*530-t));
    float3 c=sky.Sample(s_rkMap,p).rgb;
    float ray=uv.x+.34*uv.y;
    c+=float3(.98,.75,.39)*.10*pow(abs(sin(ray*22+t*.12)*cos(ray*11)),5);
    float veil=1-smoothstep(.20,.53,uv.x);
    float3 ink=lerp(float3(.075,.103,.245),float3(.072,.047,.174),uv.y);
    c=lerp(c,ink,.89*veil);
    c=lerp(c,ink,.38*smoothstep(.8,1,uv.y));
    return float4(c,1);
}
