Texture2D art : register(t0);
SamplerState s_rkMap : register(s0);
float4 u_rkColor;
float4 u_cell; // frame, or -1 for a glow, -2 for a solid indicator

float4 main(float4 pos:SV_POSITION, float2 uv:TEXCOORD0):SV_TARGET {
    if (u_cell.x < -1.5) return u_rkColor;
    if (u_cell.x < 0) return art.Sample(s_rkMap,uv)*u_rkColor;
    float2 cell=float2(fmod(u_cell.x,10),floor(u_cell.x/10));
    float4 pixel=art.Sample(s_rkMap,(cell+uv)*float2(.1,.05));
    clip(pixel.a-.5);
    return pixel*u_rkColor;
}
