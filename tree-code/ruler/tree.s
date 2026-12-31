.intel_syntax noprefix
.global _start
_start:
    mov rax, 0x000A726165792077
    push rax
    mov rax, 0x656E207970706168
    push rax
    mov rax, 0x0A20207C7C7C2020
    push rax
    mov rax, 0x0A2B2B2B2B2B2B2B
    push rax
    mov rax, 0x0A202B2B2B2B2B20
    push rax
    mov rax, 0x0A20202B2B2B2020
    push rax
    mov rax, 0x0A2020202B202020
    push rax
    mov rdx, 56
    mov rsi, rsp
    mov rdi, 1
    mov rax, 1
    syscall
    mov rax, 60
    mov rdi, 0
    syscall
