# ============================================================
#                    MEGA TERMINAL
#                     VERSION 10.0
# ============================================================

import os
import sys
import time
import random
import math
import json
import string
from datetime import datetime

# ============================================================
#                    DATABASE
# ============================================================
DATABASE = [
    {"id": 1, "name": "ELEMENT_0001", "category": "GAMING", "value": 90007},
    {"id": 2, "name": "ELEMENT_0002", "category": "SCIENCE", "value": 81889},
    {"id": 3, "name": "ELEMENT_0003", "category": "TECHNOLOGY", "value": 79476},
    {"id": 4, "name": "ELEMENT_0004", "category": "MATHS", "value": 82619},
    {"id": 5, "name": "ELEMENT_0005", "category": "COMPUTER", "value": 72846},
    {"id": 6, "name": "ELEMENT_0006", "category": "PROGRAMMING", "value": 16038},
    {"id": 7, "name": "ELEMENT_0007", "category": "GENERAL", "value": 80856},
    {"id": 8, "name": "ELEMENT_0008", "category": "PYTHON", "value": 56100},
    {"id": 9, "name": "ELEMENT_0009", "category": "GAMING", "value": 77258},
    {"id": 10, "name": "ELEMENT_0010", "category": "SCIENCE", "value": 93806},
    {"id": 11, "name": "ELEMENT_0011", "category": "TECHNOLOGY", "value": 92},
    {"id": 12, "name": "ELEMENT_0012", "category": "MATHS", "value": 61147},
    {"id": 13, "name": "ELEMENT_0013", "category": "COMPUTER", "value": 68827},
    {"id": 14, "name": "ELEMENT_0014", "category": "PROGRAMMING", "value": 24773},
    {"id": 15, "name": "ELEMENT_0015", "category": "GENERAL", "value": 35832},
    {"id": 16, "name": "ELEMENT_0016", "category": "PYTHON", "value": 90489},
    {"id": 17, "name": "ELEMENT_0017", "category": "GAMING", "value": 58494},
    {"id": 18, "name": "ELEMENT_0018", "category": "SCIENCE", "value": 41335},
    {"id": 19, "name": "ELEMENT_0019", "category": "TECHNOLOGY", "value": 39289},
    {"id": 20, "name": "ELEMENT_0020", "category": "MATHS", "value": 79616},
    {"id": 21, "name": "ELEMENT_0021", "category": "COMPUTER", "value": 62406},
    {"id": 22, "name": "ELEMENT_0022", "category": "PROGRAMMING", "value": 53373},
    {"id": 23, "name": "ELEMENT_0023", "category": "GENERAL", "value": 59041},
    {"id": 24, "name": "ELEMENT_0024", "category": "PYTHON", "value": 66221},
    {"id": 25, "name": "ELEMENT_0025", "category": "GAMING", "value": 66775},
    {"id": 26, "name": "ELEMENT_0026", "category": "SCIENCE", "value": 21433},
    {"id": 27, "name": "ELEMENT_0027", "category": "TECHNOLOGY", "value": 48852},
    {"id": 28, "name": "ELEMENT_0028", "category": "MATHS", "value": 62209},
    {"id": 29, "name": "ELEMENT_0029", "category": "COMPUTER", "value": 1009},
    {"id": 30, "name": "ELEMENT_0030", "category": "PROGRAMMING", "value": 45000},
    {"id": 31, "name": "ELEMENT_0031", "category": "GENERAL", "value": 45857},
    {"id": 32, "name": "ELEMENT_0032", "category": "PYTHON", "value": 32686},
    {"id": 33, "name": "ELEMENT_0033", "category": "GAMING", "value": 75719},
    {"id": 34, "name": "ELEMENT_0034", "category": "SCIENCE", "value": 22907},
    {"id": 35, "name": "ELEMENT_0035", "category": "TECHNOLOGY", "value": 49187},
    {"id": 36, "name": "ELEMENT_0036", "category": "MATHS", "value": 24885},
    {"id": 37, "name": "ELEMENT_0037", "category": "COMPUTER", "value": 10951},
    {"id": 38, "name": "ELEMENT_0038", "category": "PROGRAMMING", "value": 69438},
    {"id": 39, "name": "ELEMENT_0039", "category": "GENERAL", "value": 55526},
    {"id": 40, "name": "ELEMENT_0040", "category": "PYTHON", "value": 84043},
    {"id": 41, "name": "ELEMENT_0041", "category": "GAMING", "value": 75740},
    {"id": 42, "name": "ELEMENT_0042", "category": "SCIENCE", "value": 48490},
    {"id": 43, "name": "ELEMENT_0043", "category": "TECHNOLOGY", "value": 59541},
    {"id": 44, "name": "ELEMENT_0044", "category": "MATHS", "value": 27149},
    {"id": 45, "name": "ELEMENT_0045", "category": "COMPUTER", "value": 5832},
    {"id": 46, "name": "ELEMENT_0046", "category": "PROGRAMMING", "value": 63690},
    {"id": 47, "name": "ELEMENT_0047", "category": "GENERAL", "value": 16569},
    {"id": 48, "name": "ELEMENT_0048", "category": "PYTHON", "value": 14720},
    {"id": 49, "name": "ELEMENT_0049", "category": "GAMING", "value": 76866},
    {"id": 50, "name": "ELEMENT_0050", "category": "SCIENCE", "value": 54678},
    {"id": 51, "name": "ELEMENT_0051", "category": "TECHNOLOGY", "value": 54657},
    {"id": 52, "name": "ELEMENT_0052", "category": "MATHS", "value": 25441},
    {"id": 53, "name": "ELEMENT_0053", "category": "COMPUTER", "value": 69946},
    {"id": 54, "name": "ELEMENT_0054", "category": "PROGRAMMING", "value": 1294},
    {"id": 55, "name": "ELEMENT_0055", "category": "GENERAL", "value": 14021},
    {"id": 56, "name": "ELEMENT_0056", "category": "PYTHON", "value": 6030},
    {"id": 57, "name": "ELEMENT_0057", "category": "GAMING", "value": 41942},
    {"id": 58, "name": "ELEMENT_0058", "category": "SCIENCE", "value": 72064},
    {"id": 59, "name": "ELEMENT_0059", "category": "TECHNOLOGY", "value": 31248},
    {"id": 60, "name": "ELEMENT_0060", "category": "MATHS", "value": 10451},
    {"id": 61, "name": "ELEMENT_0061", "category": "COMPUTER", "value": 33978},
    {"id": 62, "name": "ELEMENT_0062", "category": "PROGRAMMING", "value": 20950},
    {"id": 63, "name": "ELEMENT_0063", "category": "GENERAL", "value": 39153},
    {"id": 64, "name": "ELEMENT_0064", "category": "PYTHON", "value": 9490},
    {"id": 65, "name": "ELEMENT_0065", "category": "GAMING", "value": 1889},
    {"id": 66, "name": "ELEMENT_0066", "category": "SCIENCE", "value": 33075},
    {"id": 67, "name": "ELEMENT_0067", "category": "TECHNOLOGY", "value": 58253},
    {"id": 68, "name": "ELEMENT_0068", "category": "MATHS", "value": 57299},
    {"id": 69, "name": "ELEMENT_0069", "category": "COMPUTER", "value": 98500},
    {"id": 70, "name": "ELEMENT_0070", "category": "PROGRAMMING", "value": 6296},
    {"id": 71, "name": "ELEMENT_0071", "category": "GENERAL", "value": 99513},
    {"id": 72, "name": "ELEMENT_0072", "category": "PYTHON", "value": 68847},
    {"id": 73, "name": "ELEMENT_0073", "category": "GAMING", "value": 41916},
    {"id": 74, "name": "ELEMENT_0074", "category": "SCIENCE", "value": 19987},
    {"id": 75, "name": "ELEMENT_0075", "category": "TECHNOLOGY", "value": 92855},
    {"id": 76, "name": "ELEMENT_0076", "category": "MATHS", "value": 58806},
    {"id": 77, "name": "ELEMENT_0077", "category": "COMPUTER", "value": 66641},
    {"id": 78, "name": "ELEMENT_0078", "category": "PROGRAMMING", "value": 86093},
    {"id": 79, "name": "ELEMENT_0079", "category": "GENERAL", "value": 72240},
    {"id": 80, "name": "ELEMENT_0080", "category": "PYTHON", "value": 14180},
    {"id": 81, "name": "ELEMENT_0081", "category": "GAMING", "value": 58687},
    {"id": 82, "name": "ELEMENT_0082", "category": "SCIENCE", "value": 42676},
    {"id": 83, "name": "ELEMENT_0083", "category": "TECHNOLOGY", "value": 84829},
    {"id": 84, "name": "ELEMENT_0084", "category": "MATHS", "value": 51698},
    {"id": 85, "name": "ELEMENT_0085", "category": "COMPUTER", "value": 46961},
    {"id": 86, "name": "ELEMENT_0086", "category": "PROGRAMMING", "value": 8917},
    {"id": 87, "name": "ELEMENT_0087", "category": "GENERAL", "value": 82753},
    {"id": 88, "name": "ELEMENT_0088", "category": "PYTHON", "value": 43902},
    {"id": 89, "name": "ELEMENT_0089", "category": "GAMING", "value": 45206},
    {"id": 90, "name": "ELEMENT_0090", "category": "SCIENCE", "value": 6539},
    {"id": 91, "name": "ELEMENT_0091", "category": "TECHNOLOGY", "value": 37808},
    {"id": 92, "name": "ELEMENT_0092", "category": "MATHS", "value": 43842},
    {"id": 93, "name": "ELEMENT_0093", "category": "COMPUTER", "value": 94198},
    {"id": 94, "name": "ELEMENT_0094", "category": "PROGRAMMING", "value": 52890},
    {"id": 95, "name": "ELEMENT_0095", "category": "GENERAL", "value": 59108},
    {"id": 96, "name": "ELEMENT_0096", "category": "PYTHON", "value": 94285},
    {"id": 97, "name": "ELEMENT_0097", "category": "GAMING", "value": 99029},
    {"id": 98, "name": "ELEMENT_0098", "category": "SCIENCE", "value": 78463},
    {"id": 99, "name": "ELEMENT_0099", "category": "TECHNOLOGY", "value": 80771},
    {"id": 100, "name": "ELEMENT_0100", "category": "MATHS", "value": 60661},
    {"id": 101, "name": "ELEMENT_0101", "category": "COMPUTER", "value": 88886},
    {"id": 102, "name": "ELEMENT_0102", "category": "PROGRAMMING", "value": 58135},
    {"id": 103, "name": "ELEMENT_0103", "category": "GENERAL", "value": 16163},
    {"id": 104, "name": "ELEMENT_0104", "category": "PYTHON", "value": 3805},
    {"id": 105, "name": "ELEMENT_0105", "category": "GAMING", "value": 43525},
    {"id": 106, "name": "ELEMENT_0106", "category": "SCIENCE", "value": 56981},
    {"id": 107, "name": "ELEMENT_0107", "category": "TECHNOLOGY", "value": 96544},
    {"id": 108, "name": "ELEMENT_0108", "category": "MATHS", "value": 26785},
    {"id": 109, "name": "ELEMENT_0109", "category": "COMPUTER", "value": 26964},
    {"id": 110, "name": "ELEMENT_0110", "category": "PROGRAMMING", "value": 58750},
    {"id": 111, "name": "ELEMENT_0111", "category": "GENERAL", "value": 14864},
    {"id": 112, "name": "ELEMENT_0112", "category": "PYTHON", "value": 78907},
    {"id": 113, "name": "ELEMENT_0113", "category": "GAMING", "value": 36605},
    {"id": 114, "name": "ELEMENT_0114", "category": "SCIENCE", "value": 73678},
    {"id": 115, "name": "ELEMENT_0115", "category": "TECHNOLOGY", "value": 71224},
    {"id": 116, "name": "ELEMENT_0116", "category": "MATHS", "value": 65644},
    {"id": 117, "name": "ELEMENT_0117", "category": "COMPUTER", "value": 4745},
    {"id": 118, "name": "ELEMENT_0118", "category": "PROGRAMMING", "value": 67884},
    {"id": 119, "name": "ELEMENT_0119", "category": "GENERAL", "value": 74179},
    {"id": 120, "name": "ELEMENT_0120", "category": "PYTHON", "value": 54132},
    {"id": 121, "name": "ELEMENT_0121", "category": "GAMING", "value": 13446},
    {"id": 122, "name": "ELEMENT_0122", "category": "SCIENCE", "value": 39002},
    {"id": 123, "name": "ELEMENT_0123", "category": "TECHNOLOGY", "value": 17157},
    {"id": 124, "name": "ELEMENT_0124", "category": "MATHS", "value": 75204},
    {"id": 125, "name": "ELEMENT_0125", "category": "COMPUTER", "value": 36599},
    {"id": 126, "name": "ELEMENT_0126", "category": "PROGRAMMING", "value": 62009},
    {"id": 127, "name": "ELEMENT_0127", "category": "GENERAL", "value": 58255},
    {"id": 128, "name": "ELEMENT_0128", "category": "PYTHON", "value": 87635},
    {"id": 129, "name": "ELEMENT_0129", "category": "GAMING", "value": 78966},
    {"id": 130, "name": "ELEMENT_0130", "category": "SCIENCE", "value": 32189},
    {"id": 131, "name": "ELEMENT_0131", "category": "TECHNOLOGY", "value": 62200},
    {"id": 132, "name": "ELEMENT_0132", "category": "MATHS", "value": 1427},
    {"id": 133, "name": "ELEMENT_0133", "category": "COMPUTER", "value": 77332},
    {"id": 134, "name": "ELEMENT_0134", "category": "PROGRAMMING", "value": 87128},
    {"id": 135, "name": "ELEMENT_0135", "category": "GENERAL", "value": 33888},
    {"id": 136, "name": "ELEMENT_0136", "category": "PYTHON", "value": 1071},
    {"id": 137, "name": "ELEMENT_0137", "category": "GAMING", "value": 92971},
    {"id": 138, "name": "ELEMENT_0138", "category": "SCIENCE", "value": 43396},
    {"id": 139, "name": "ELEMENT_0139", "category": "TECHNOLOGY", "value": 50599},
    {"id": 140, "name": "ELEMENT_0140", "category": "MATHS", "value": 59946},
    {"id": 141, "name": "ELEMENT_0141", "category": "COMPUTER", "value": 75393},
    {"id": 142, "name": "ELEMENT_0142", "category": "PROGRAMMING", "value": 41899},
    {"id": 143, "name": "ELEMENT_0143", "category": "GENERAL", "value": 40881},
    {"id": 144, "name": "ELEMENT_0144", "category": "PYTHON", "value": 16754},
    {"id": 145, "name": "ELEMENT_0145", "category": "GAMING", "value": 27099},
    {"id": 146, "name": "ELEMENT_0146", "category": "SCIENCE", "value": 32461},
    {"id": 147, "name": "ELEMENT_0147", "category": "TECHNOLOGY", "value": 84441},
    {"id": 148, "name": "ELEMENT_0148", "category": "MATHS", "value": 91926},
    {"id": 149, "name": "ELEMENT_0149", "category": "COMPUTER", "value": 98889},
    {"id": 150, "name": "ELEMENT_0150", "category": "PROGRAMMING", "value": 6445},
    {"id": 151, "name": "ELEMENT_0151", "category": "GENERAL", "value": 8879},
    {"id": 152, "name": "ELEMENT_0152", "category": "PYTHON", "value": 42672},
    {"id": 153, "name": "ELEMENT_0153", "category": "GAMING", "value": 38891},
    {"id": 154, "name": "ELEMENT_0154", "category": "SCIENCE", "value": 18800},
    {"id": 155, "name": "ELEMENT_0155", "category": "TECHNOLOGY", "value": 63579},
    {"id": 156, "name": "ELEMENT_0156", "category": "MATHS", "value": 42709},
    {"id": 157, "name": "ELEMENT_0157", "category": "COMPUTER", "value": 78797},
    {"id": 158, "name": "ELEMENT_0158", "category": "PROGRAMMING", "value": 71317},
    {"id": 159, "name": "ELEMENT_0159", "category": "GENERAL", "value": 31983},
    {"id": 160, "name": "ELEMENT_0160", "category": "PYTHON", "value": 9781},
    {"id": 161, "name": "ELEMENT_0161", "category": "GAMING", "value": 48601},
    {"id": 162, "name": "ELEMENT_0162", "category": "SCIENCE", "value": 12668},
    {"id": 163, "name": "ELEMENT_0163", "category": "TECHNOLOGY", "value": 50512},
    {"id": 164, "name": "ELEMENT_0164", "category": "MATHS", "value": 98223},
    {"id": 165, "name": "ELEMENT_0165", "category": "COMPUTER", "value": 41595},
    {"id": 166, "name": "ELEMENT_0166", "category": "PROGRAMMING", "value": 49650},
    {"id": 167, "name": "ELEMENT_0167", "category": "GENERAL", "value": 70829},
    {"id": 168, "name": "ELEMENT_0168", "category": "PYTHON", "value": 92737},
    {"id": 169, "name": "ELEMENT_0169", "category": "GAMING", "value": 49617},
    {"id": 170, "name": "ELEMENT_0170", "category": "SCIENCE", "value": 95947},
    {"id": 171, "name": "ELEMENT_0171", "category": "TECHNOLOGY", "value": 25722},
    {"id": 172, "name": "ELEMENT_0172", "category": "MATHS", "value": 36287},
    {"id": 173, "name": "ELEMENT_0173", "category": "COMPUTER", "value": 7630},
    {"id": 174, "name": "ELEMENT_0174", "category": "PROGRAMMING", "value": 41433},
    {"id": 175, "name": "ELEMENT_0175", "category": "GENERAL", "value": 37264},
    {"id": 176, "name": "ELEMENT_0176", "category": "PYTHON", "value": 21010},
    {"id": 177, "name": "ELEMENT_0177", "category": "GAMING", "value": 75768},
    {"id": 178, "name": "ELEMENT_0178", "category": "SCIENCE", "value": 78918},
    {"id": 179, "name": "ELEMENT_0179", "category": "TECHNOLOGY", "value": 74072},
    {"id": 180, "name": "ELEMENT_0180", "category": "MATHS", "value": 65448},
    {"id": 181, "name": "ELEMENT_0181", "category": "COMPUTER", "value": 1491},
    {"id": 182, "name": "ELEMENT_0182", "category": "PROGRAMMING", "value": 13266},
    {"id": 183, "name": "ELEMENT_0183", "category": "GENERAL", "value": 57219},
    {"id": 184, "name": "ELEMENT_0184", "category": "PYTHON", "value": 43561},
    {"id": 185, "name": "ELEMENT_0185", "category": "GAMING", "value": 3901},
    {"id": 186, "name": "ELEMENT_0186", "category": "SCIENCE", "value": 64477},
    {"id": 187, "name": "ELEMENT_0187", "category": "TECHNOLOGY", "value": 61227},
    {"id": 188, "name": "ELEMENT_0188", "category": "MATHS", "value": 36250},
    {"id": 189, "name": "ELEMENT_0189", "category": "COMPUTER", "value": 15607},
    {"id": 190, "name": "ELEMENT_0190", "category": "PROGRAMMING", "value": 17501},
    {"id": 191, "name": "ELEMENT_0191", "category": "GENERAL", "value": 97891},
    {"id": 192, "name": "ELEMENT_0192", "category": "PYTHON", "value": 27013},
    {"id": 193, "name": "ELEMENT_0193", "category": "GAMING", "value": 77062},
    {"id": 194, "name": "ELEMENT_0194", "category": "SCIENCE", "value": 89703},
    {"id": 195, "name": "ELEMENT_0195", "category": "TECHNOLOGY", "value": 23520},
    {"id": 196, "name": "ELEMENT_0196", "category": "MATHS", "value": 26456},
    {"id": 197, "name": "ELEMENT_0197", "category": "COMPUTER", "value": 7313},
    {"id": 198, "name": "ELEMENT_0198", "category": "PROGRAMMING", "value": 54135},
    {"id": 199, "name": "ELEMENT_0199", "category": "GENERAL", "value": 45604},
    {"id": 200, "name": "ELEMENT_0200", "category": "PYTHON", "value": 29374},
    {"id": 201, "name": "ELEMENT_0201", "category": "GAMING", "value": 28776},
    {"id": 202, "name": "ELEMENT_0202", "category": "SCIENCE", "value": 29780},
    {"id": 203, "name": "ELEMENT_0203", "category": "TECHNOLOGY", "value": 82911},
    {"id": 204, "name": "ELEMENT_0204", "category": "MATHS", "value": 14611},
    {"id": 205, "name": "ELEMENT_0205", "category": "COMPUTER", "value": 81113},
    {"id": 206, "name": "ELEMENT_0206", "category": "PROGRAMMING", "value": 39234},
    {"id": 207, "name": "ELEMENT_0207", "category": "GENERAL", "value": 73602},
    {"id": 208, "name": "ELEMENT_0208", "category": "PYTHON", "value": 10553},
    {"id": 209, "name": "ELEMENT_0209", "category": "GAMING", "value": 37451},
    {"id": 210, "name": "ELEMENT_0210", "category": "SCIENCE", "value": 18572},
    {"id": 211, "name": "ELEMENT_0211", "category": "TECHNOLOGY", "value": 82653},
    {"id": 212, "name": "ELEMENT_0212", "category": "MATHS", "value": 7762},
    {"id": 213, "name": "ELEMENT_0213", "category": "COMPUTER", "value": 46736},
    {"id": 214, "name": "ELEMENT_0214", "category": "PROGRAMMING", "value": 83187},
    {"id": 215, "name": "ELEMENT_0215", "category": "GENERAL", "value": 3530},
    {"id": 216, "name": "ELEMENT_0216", "category": "PYTHON", "value": 83111},
    {"id": 217, "name": "ELEMENT_0217", "category": "GAMING", "value": 7958},
    {"id": 218, "name": "ELEMENT_0218", "category": "SCIENCE", "value": 14110},
    {"id": 219, "name": "ELEMENT_0219", "category": "TECHNOLOGY", "value": 53908},
    {"id": 220, "name": "ELEMENT_0220", "category": "MATHS", "value": 50007},
    {"id": 221, "name": "ELEMENT_0221", "category": "COMPUTER", "value": 24455},
    {"id": 222, "name": "ELEMENT_0222", "category": "PROGRAMMING", "value": 12354},
    {"id": 223, "name": "ELEMENT_0223", "category": "GENERAL", "value": 84097},
    {"id": 224, "name": "ELEMENT_0224", "category": "PYTHON", "value": 75237},
    {"id": 225, "name": "ELEMENT_0225", "category": "GAMING", "value": 37588},
    {"id": 226, "name": "ELEMENT_0226", "category": "SCIENCE", "value": 20346},
    {"id": 227, "name": "ELEMENT_0227", "category": "TECHNOLOGY", "value": 53867},
    {"id": 228, "name": "ELEMENT_0228", "category": "MATHS", "value": 62617},
    {"id": 229, "name": "ELEMENT_0229", "category": "COMPUTER", "value": 46463},
    {"id": 230, "name": "ELEMENT_0230", "category": "PROGRAMMING", "value": 59778},
    {"id": 231, "name": "ELEMENT_0231", "category": "GENERAL", "value": 63513},
    {"id": 232, "name": "ELEMENT_0232", "category": "PYTHON", "value": 7443},
    {"id": 233, "name": "ELEMENT_0233", "category": "GAMING", "value": 13295},
    {"id": 234, "name": "ELEMENT_0234", "category": "SCIENCE", "value": 70161},
    {"id": 235, "name": "ELEMENT_0235", "category": "TECHNOLOGY", "value": 24527},
    {"id": 236, "name": "ELEMENT_0236", "category": "MATHS", "value": 81073},
    {"id": 237, "name": "ELEMENT_0237", "category": "COMPUTER", "value": 66325},
    {"id": 238, "name": "ELEMENT_0238", "category": "PROGRAMMING", "value": 39795},
    {"id": 239, "name": "ELEMENT_0239", "category": "GENERAL", "value": 38964},
    {"id": 240, "name": "ELEMENT_0240", "category": "PYTHON", "value": 12398},
    {"id": 241, "name": "ELEMENT_0241", "category": "GAMING", "value": 58154},
    {"id": 242, "name": "ELEMENT_0242", "category": "SCIENCE", "value": 81892},
    {"id": 243, "name": "ELEMENT_0243", "category": "TECHNOLOGY", "value": 27330},
    {"id": 244, "name": "ELEMENT_0244", "category": "MATHS", "value": 90063},
    {"id": 245, "name": "ELEMENT_0245", "category": "COMPUTER", "value": 30894},
    {"id": 246, "name": "ELEMENT_0246", "category": "PROGRAMMING", "value": 54020},
    {"id": 247, "name": "ELEMENT_0247", "category": "GENERAL", "value": 77144},
    {"id": 248, "name": "ELEMENT_0248", "category": "PYTHON", "value": 46275},
    {"id": 249, "name": "ELEMENT_0249", "category": "GAMING", "value": 63620},
    {"id": 250, "name": "ELEMENT_0250", "category": "SCIENCE", "value": 64226},
    {"id": 251, "name": "ELEMENT_0251", "category": "TECHNOLOGY", "value": 52516},
    {"id": 252, "name": "ELEMENT_0252", "category": "MATHS", "value": 26621},
    {"id": 253, "name": "ELEMENT_0253", "category": "COMPUTER", "value": 87412},
    {"id": 254, "name": "ELEMENT_0254", "category": "PROGRAMMING", "value": 73188},
    {"id": 255, "name": "ELEMENT_0255", "category": "GENERAL", "value": 11709},
    {"id": 256, "name": "ELEMENT_0256", "category": "PYTHON", "value": 71467},
    {"id": 257, "name": "ELEMENT_0257", "category": "GAMING", "value": 59689},
    {"id": 258, "name": "ELEMENT_0258", "category": "SCIENCE", "value": 39222},
    {"id": 259, "name": "ELEMENT_0259", "category": "TECHNOLOGY", "value": 16921},
    {"id": 260, "name": "ELEMENT_0260", "category": "MATHS", "value": 30972},
    {"id": 261, "name": "ELEMENT_0261", "category": "COMPUTER", "value": 50400},
    {"id": 262, "name": "ELEMENT_0262", "category": "PROGRAMMING", "value": 71510},
    {"id": 263, "name": "ELEMENT_0263", "category": "GENERAL", "value": 11302},
    {"id": 264, "name": "ELEMENT_0264", "category": "PYTHON", "value": 44527},
    {"id": 265, "name": "ELEMENT_0265", "category": "GAMING", "value": 86389},
    {"id": 266, "name": "ELEMENT_0266", "category": "SCIENCE", "value": 2583},
    {"id": 267, "name": "ELEMENT_0267", "category": "TECHNOLOGY", "value": 9129},
    {"id": 268, "name": "ELEMENT_0268", "category": "MATHS", "value": 78587},
    {"id": 269, "name": "ELEMENT_0269", "category": "COMPUTER", "value": 80977},
    {"id": 270, "name": "ELEMENT_0270", "category": "PROGRAMMING", "value": 88824},
    {"id": 271, "name": "ELEMENT_0271", "category": "GENERAL", "value": 82117},
    {"id": 272, "name": "ELEMENT_0272", "category": "PYTHON", "value": 89317},
    {"id": 273, "name": "ELEMENT_0273", "category": "GAMING", "value": 70590},
    {"id": 274, "name": "ELEMENT_0274", "category": "SCIENCE", "value": 76962},
    {"id": 275, "name": "ELEMENT_0275", "category": "TECHNOLOGY", "value": 32243},
    {"id": 276, "name": "ELEMENT_0276", "category": "MATHS", "value": 23582},
    {"id": 277, "name": "ELEMENT_0277", "category": "COMPUTER", "value": 35942},
    {"id": 278, "name": "ELEMENT_0278", "category": "PROGRAMMING", "value": 21320},
    {"id": 279, "name": "ELEMENT_0279", "category": "GENERAL", "value": 16281},
    {"id": 280, "name": "ELEMENT_0280", "category": "PYTHON", "value": 21117},
    {"id": 281, "name": "ELEMENT_0281", "category": "GAMING", "value": 55435},
    {"id": 282, "name": "ELEMENT_0282", "category": "SCIENCE", "value": 10589},
    {"id": 283, "name": "ELEMENT_0283", "category": "TECHNOLOGY", "value": 83779},
    {"id": 284, "name": "ELEMENT_0284", "category": "MATHS", "value": 40222},
    {"id": 285, "name": "ELEMENT_0285", "category": "COMPUTER", "value": 5361},
    {"id": 286, "name": "ELEMENT_0286", "category": "PROGRAMMING", "value": 47000},
    {"id": 287, "name": "ELEMENT_0287", "category": "GENERAL", "value": 77834},
    {"id": 288, "name": "ELEMENT_0288", "category": "PYTHON", "value": 45354},
    {"id": 289, "name": "ELEMENT_0289", "category": "GAMING", "value": 57786},
    {"id": 290, "name": "ELEMENT_0290", "category": "SCIENCE", "value": 81672},
    {"id": 291, "name": "ELEMENT_0291", "category": "TECHNOLOGY", "value": 71381},
    {"id": 292, "name": "ELEMENT_0292", "category": "MATHS", "value": 14059},
    {"id": 293, "name": "ELEMENT_0293", "category": "COMPUTER", "value": 9546},
    {"id": 294, "name": "ELEMENT_0294", "category": "PROGRAMMING", "value": 57575},
    {"id": 295, "name": "ELEMENT_0295", "category": "GENERAL", "value": 76162},
    {"id": 296, "name": "ELEMENT_0296", "category": "PYTHON", "value": 58129},
    {"id": 297, "name": "ELEMENT_0297", "category": "GAMING", "value": 32398},
    {"id": 298, "name": "ELEMENT_0298", "category": "SCIENCE", "value": 88063},
    {"id": 299, "name": "ELEMENT_0299", "category": "TECHNOLOGY", "value": 36292},
    {"id": 300, "name": "ELEMENT_0300", "category": "MATHS", "value": 6411},
    {"id": 301, "name": "ELEMENT_0301", "category": "COMPUTER", "value": 53078},
    {"id": 302, "name": "ELEMENT_0302", "category": "PROGRAMMING", "value": 23709},
    {"id": 303, "name": "ELEMENT_0303", "category": "GENERAL", "value": 76817},
    {"id": 304, "name": "ELEMENT_0304", "category": "PYTHON", "value": 8141},
    {"id": 305, "name": "ELEMENT_0305", "category": "GAMING", "value": 65450},
    {"id": 306, "name": "ELEMENT_0306", "category": "SCIENCE", "value": 61142},
    {"id": 307, "name": "ELEMENT_0307", "category": "TECHNOLOGY", "value": 56813},
    {"id": 308, "name": "ELEMENT_0308", "category": "MATHS", "value": 63315},
    {"id": 309, "name": "ELEMENT_0309", "category": "COMPUTER", "value": 58526},
    {"id": 310, "name": "ELEMENT_0310", "category": "PROGRAMMING", "value": 24532},
    {"id": 311, "name": "ELEMENT_0311", "category": "GENERAL", "value": 70332},
    {"id": 312, "name": "ELEMENT_0312", "category": "PYTHON", "value": 6989},
    {"id": 313, "name": "ELEMENT_0313", "category": "GAMING", "value": 37902},
    {"id": 314, "name": "ELEMENT_0314", "category": "SCIENCE", "value": 76331},
    {"id": 315, "name": "ELEMENT_0315", "category": "TECHNOLOGY", "value": 95654},
    {"id": 316, "name": "ELEMENT_0316", "category": "MATHS", "value": 40571},
    {"id": 317, "name": "ELEMENT_0317", "category": "COMPUTER", "value": 15537},
    {"id": 318, "name": "ELEMENT_0318", "category": "PROGRAMMING", "value": 6042},
    {"id": 319, "name": "ELEMENT_0319", "category": "GENERAL", "value": 6388},
    {"id": 320, "name": "ELEMENT_0320", "category": "PYTHON", "value": 10137},
    {"id": 321, "name": "ELEMENT_0321", "category": "GAMING", "value": 87444},
    {"id": 322, "name": "ELEMENT_0322", "category": "SCIENCE", "value": 72271},
    {"id": 323, "name": "ELEMENT_0323", "category": "TECHNOLOGY", "value": 69940},
    {"id": 324, "name": "ELEMENT_0324", "category": "MATHS", "value": 58949},
    {"id": 325, "name": "ELEMENT_0325", "category": "COMPUTER", "value": 29579},
    {"id": 326, "name": "ELEMENT_0326", "category": "PROGRAMMING", "value": 68101},
    {"id": 327, "name": "ELEMENT_0327", "category": "GENERAL", "value": 19485},
    {"id": 328, "name": "ELEMENT_0328", "category": "PYTHON", "value": 53976},
    {"id": 329, "name": "ELEMENT_0329", "category": "GAMING", "value": 44766},
    {"id": 330, "name": "ELEMENT_0330", "category": "SCIENCE", "value": 19214},
    {"id": 331, "name": "ELEMENT_0331", "category": "TECHNOLOGY", "value": 39954},
    {"id": 332, "name": "ELEMENT_0332", "category": "MATHS", "value": 34529},
    {"id": 333, "name": "ELEMENT_0333", "category": "COMPUTER", "value": 43271},
    {"id": 334, "name": "ELEMENT_0334", "category": "PROGRAMMING", "value": 32690},
    {"id": 335, "name": "ELEMENT_0335", "category": "GENERAL", "value": 45585},
    {"id": 336, "name": "ELEMENT_0336", "category": "PYTHON", "value": 20751},
    {"id": 337, "name": "ELEMENT_0337", "category": "GAMING", "value": 32995},
    {"id": 338, "name": "ELEMENT_0338", "category": "SCIENCE", "value": 69110},
    {"id": 339, "name": "ELEMENT_0339", "category": "TECHNOLOGY", "value": 41090},
    {"id": 340, "name": "ELEMENT_0340", "category": "MATHS", "value": 58282},
    {"id": 341, "name": "ELEMENT_0341", "category": "COMPUTER", "value": 76743},
    {"id": 342, "name": "ELEMENT_0342", "category": "PROGRAMMING", "value": 41638},
    {"id": 343, "name": "ELEMENT_0343", "category": "GENERAL", "value": 22982},
    {"id": 344, "name": "ELEMENT_0344", "category": "PYTHON", "value": 17871},
    {"id": 345, "name": "ELEMENT_0345", "category": "GAMING", "value": 46584},
    {"id": 346, "name": "ELEMENT_0346", "category": "SCIENCE", "value": 50550},
    {"id": 347, "name": "ELEMENT_0347", "category": "TECHNOLOGY", "value": 64623},
    {"id": 348, "name": "ELEMENT_0348", "category": "MATHS", "value": 18866},
    {"id": 349, "name": "ELEMENT_0349", "category": "COMPUTER", "value": 96792},
    {"id": 350, "name": "ELEMENT_0350", "category": "PROGRAMMING", "value": 75770},
    {"id": 351, "name": "ELEMENT_0351", "category": "GENERAL", "value": 81557},
    {"id": 352, "name": "ELEMENT_0352", "category": "PYTHON", "value": 89788},
    {"id": 353, "name": "ELEMENT_0353", "category": "GAMING", "value": 56824},
    {"id": 354, "name": "ELEMENT_0354", "category": "SCIENCE", "value": 14004},
    {"id": 355, "name": "ELEMENT_0355", "category": "TECHNOLOGY", "value": 63315},
    {"id": 356, "name": "ELEMENT_0356", "category": "MATHS", "value": 72726},
    {"id": 357, "name": "ELEMENT_0357", "category": "COMPUTER", "value": 71513},
    {"id": 358, "name": "ELEMENT_0358", "category": "PROGRAMMING", "value": 16393},
    {"id": 359, "name": "ELEMENT_0359", "category": "GENERAL", "value": 62341},
    {"id": 360, "name": "ELEMENT_0360", "category": "PYTHON", "value": 65343},
    {"id": 361, "name": "ELEMENT_0361", "category": "GAMING", "value": 32577},
    {"id": 362, "name": "ELEMENT_0362", "category": "SCIENCE", "value": 87385},
    {"id": 363, "name": "ELEMENT_0363", "category": "TECHNOLOGY", "value": 57430},
    {"id": 364, "name": "ELEMENT_0364", "category": "MATHS", "value": 7969},
    {"id": 365, "name": "ELEMENT_0365", "category": "COMPUTER", "value": 45372},
    {"id": 366, "name": "ELEMENT_0366", "category": "PROGRAMMING", "value": 59817},
    {"id": 367, "name": "ELEMENT_0367", "category": "GENERAL", "value": 61286},
    {"id": 368, "name": "ELEMENT_0368", "category": "PYTHON", "value": 92856},
    {"id": 369, "name": "ELEMENT_0369", "category": "GAMING", "value": 14912},
    {"id": 370, "name": "ELEMENT_0370", "category": "SCIENCE", "value": 34876},
    {"id": 371, "name": "ELEMENT_0371", "category": "TECHNOLOGY", "value": 97126},
    {"id": 372, "name": "ELEMENT_0372", "category": "MATHS", "value": 4211},
    {"id": 373, "name": "ELEMENT_0373", "category": "COMPUTER", "value": 1903},
    {"id": 374, "name": "ELEMENT_0374", "category": "PROGRAMMING", "value": 27460},
    {"id": 375, "name": "ELEMENT_0375", "category": "GENERAL", "value": 39773},
    {"id": 376, "name": "ELEMENT_0376", "category": "PYTHON", "value": 49062},
    {"id": 377, "name": "ELEMENT_0377", "category": "GAMING", "value": 55267},
    {"id": 378, "name": "ELEMENT_0378", "category": "SCIENCE", "value": 43952},
    {"id": 379, "name": "ELEMENT_0379", "category": "TECHNOLOGY", "value": 58105},
    {"id": 380, "name": "ELEMENT_0380", "category": "MATHS", "value": 88664},
    {"id": 381, "name": "ELEMENT_0381", "category": "COMPUTER", "value": 49377},
    {"id": 382, "name": "ELEMENT_0382", "category": "PROGRAMMING", "value": 86687},
    {"id": 383, "name": "ELEMENT_0383", "category": "GENERAL", "value": 36460},
    {"id": 384, "name": "ELEMENT_0384", "category": "PYTHON", "value": 31430},
    {"id": 385, "name": "ELEMENT_0385", "category": "GAMING", "value": 88989},
    {"id": 386, "name": "ELEMENT_0386", "category": "SCIENCE", "value": 93257},
    {"id": 387, "name": "ELEMENT_0387", "category": "TECHNOLOGY", "value": 57147},
    {"id": 388, "name": "ELEMENT_0388", "category": "MATHS", "value": 4521},
    {"id": 389, "name": "ELEMENT_0389", "category": "COMPUTER", "value": 71154},
    {"id": 390, "name": "ELEMENT_0390", "category": "PROGRAMMING", "value": 41795},
    {"id": 391, "name": "ELEMENT_0391", "category": "GENERAL", "value": 93976},
    {"id": 392, "name": "ELEMENT_0392", "category": "PYTHON", "value": 79044},
    {"id": 393, "name": "ELEMENT_0393", "category": "GAMING", "value": 56857},
    {"id": 394, "name": "ELEMENT_0394", "category": "SCIENCE", "value": 6994},
    {"id": 395, "name": "ELEMENT_0395", "category": "TECHNOLOGY", "value": 73953},
    {"id": 396, "name": "ELEMENT_0396", "category": "MATHS", "value": 908},
    {"id": 397, "name": "ELEMENT_0397", "category": "COMPUTER", "value": 7365},
    {"id": 398, "name": "ELEMENT_0398", "category": "PROGRAMMING", "value": 95140},
    {"id": 399, "name": "ELEMENT_0399", "category": "GENERAL", "value": 5319},
    {"id": 400, "name": "ELEMENT_0400", "category": "PYTHON", "value": 69644},
    {"id": 401, "name": "ELEMENT_0401", "category": "GAMING", "value": 9429},
    {"id": 402, "name": "ELEMENT_0402", "category": "SCIENCE", "value": 97751},
    {"id": 403, "name": "ELEMENT_0403", "category": "TECHNOLOGY", "value": 33360},
    {"id": 404, "name": "ELEMENT_0404", "category": "MATHS", "value": 85999},
    {"id": 405, "name": "ELEMENT_0405", "category": "COMPUTER", "value": 58307},
    {"id": 406, "name": "ELEMENT_0406", "category": "PROGRAMMING", "value": 93581},
    {"id": 407, "name": "ELEMENT_0407", "category": "GENERAL", "value": 63897},
    {"id": 408, "name": "ELEMENT_0408", "category": "PYTHON", "value": 76101},
    {"id": 409, "name": "ELEMENT_0409", "category": "GAMING", "value": 37099},
    {"id": 410, "name": "ELEMENT_0410", "category": "SCIENCE", "value": 15384},
    {"id": 411, "name": "ELEMENT_0411", "category": "TECHNOLOGY", "value": 86895},
    {"id": 412, "name": "ELEMENT_0412", "category": "MATHS", "value": 40280},
    {"id": 413, "name": "ELEMENT_0413", "category": "COMPUTER", "value": 29091},
    {"id": 414, "name": "ELEMENT_0414", "category": "PROGRAMMING", "value": 73801},
    {"id": 415, "name": "ELEMENT_0415", "category": "GENERAL", "value": 93377},
    {"id": 416, "name": "ELEMENT_0416", "category": "PYTHON", "value": 3260},
    {"id": 417, "name": "ELEMENT_0417", "category": "GAMING", "value": 2422},
    {"id": 418, "name": "ELEMENT_0418", "category": "SCIENCE", "value": 93234},
    {"id": 419, "name": "ELEMENT_0419", "category": "TECHNOLOGY", "value": 34443},
    {"id": 420, "name": "ELEMENT_0420", "category": "MATHS", "value": 37837},
    {"id": 421, "name": "ELEMENT_0421", "category": "COMPUTER", "value": 21064},
    {"id": 422, "name": "ELEMENT_0422", "category": "PROGRAMMING", "value": 19981},
    {"id": 423, "name": "ELEMENT_0423", "category": "GENERAL", "value": 7239},
    {"id": 424, "name": "ELEMENT_0424", "category": "PYTHON", "value": 2759},
    {"id": 425, "name": "ELEMENT_0425", "category": "GAMING", "value": 46176},
    {"id": 426, "name": "ELEMENT_0426", "category": "SCIENCE", "value": 85610},
    {"id": 427, "name": "ELEMENT_0427", "category": "TECHNOLOGY", "value": 69017},
    {"id": 428, "name": "ELEMENT_0428", "category": "MATHS", "value": 1319},
    {"id": 429, "name": "ELEMENT_0429", "category": "COMPUTER", "value": 94672},
    {"id": 430, "name": "ELEMENT_0430", "category": "PROGRAMMING", "value": 53786},
    {"id": 431, "name": "ELEMENT_0431", "category": "GENERAL", "value": 90269},
    {"id": 432, "name": "ELEMENT_0432", "category": "PYTHON", "value": 34615},
    {"id": 433, "name": "ELEMENT_0433", "category": "GAMING", "value": 66229},
    {"id": 434, "name": "ELEMENT_0434", "category": "SCIENCE", "value": 96185},
    {"id": 435, "name": "ELEMENT_0435", "category": "TECHNOLOGY", "value": 16301},
    {"id": 436, "name": "ELEMENT_0436", "category": "MATHS", "value": 88194},
    {"id": 437, "name": "ELEMENT_0437", "category": "COMPUTER", "value": 41387},
    {"id": 438, "name": "ELEMENT_0438", "category": "PROGRAMMING", "value": 6727},
    {"id": 439, "name": "ELEMENT_0439", "category": "GENERAL", "value": 32795},
    {"id": 440, "name": "ELEMENT_0440", "category": "PYTHON", "value": 8310},
    {"id": 441, "name": "ELEMENT_0441", "category": "GAMING", "value": 94798},
    {"id": 442, "name": "ELEMENT_0442", "category": "SCIENCE", "value": 71733},
    {"id": 443, "name": "ELEMENT_0443", "category": "TECHNOLOGY", "value": 81475},
    {"id": 444, "name": "ELEMENT_0444", "category": "MATHS", "value": 99579},
    {"id": 445, "name": "ELEMENT_0445", "category": "COMPUTER", "value": 25516},
    {"id": 446, "name": "ELEMENT_0446", "category": "PROGRAMMING", "value": 98270},
    {"id": 447, "name": "ELEMENT_0447", "category": "GENERAL", "value": 9066},
    {"id": 448, "name": "ELEMENT_0448", "category": "PYTHON", "value": 31943},
    {"id": 449, "name": "ELEMENT_0449", "category": "GAMING", "value": 61582},
    {"id": 450, "name": "ELEMENT_0450", "category": "SCIENCE", "value": 6812},
    {"id": 451, "name": "ELEMENT_0451", "category": "TECHNOLOGY", "value": 68008},
    {"id": 452, "name": "ELEMENT_0452", "category": "MATHS", "value": 78034},
    {"id": 453, "name": "ELEMENT_0453", "category": "COMPUTER", "value": 71320},
    {"id": 454, "name": "ELEMENT_0454", "category": "PROGRAMMING", "value": 47201},
    {"id": 455, "name": "ELEMENT_0455", "category": "GENERAL", "value": 77431},
    {"id": 456, "name": "ELEMENT_0456", "category": "PYTHON", "value": 60792},
    {"id": 457, "name": "ELEMENT_0457", "category": "GAMING", "value": 72875},
    {"id": 458, "name": "ELEMENT_0458", "category": "SCIENCE", "value": 75153},
    {"id": 459, "name": "ELEMENT_0459", "category": "TECHNOLOGY", "value": 38263},
    {"id": 460, "name": "ELEMENT_0460", "category": "MATHS", "value": 85967},
    {"id": 461, "name": "ELEMENT_0461", "category": "COMPUTER", "value": 95741},
    {"id": 462, "name": "ELEMENT_0462", "category": "PROGRAMMING", "value": 35982},
    {"id": 463, "name": "ELEMENT_0463", "category": "GENERAL", "value": 69205},
    {"id": 464, "name": "ELEMENT_0464", "category": "PYTHON", "value": 80610},
    {"id": 465, "name": "ELEMENT_0465", "category": "GAMING", "value": 92109},
    {"id": 466, "name": "ELEMENT_0466", "category": "SCIENCE", "value": 96645},
    {"id": 467, "name": "ELEMENT_0467", "category": "TECHNOLOGY", "value": 62423},
    {"id": 468, "name": "ELEMENT_0468", "category": "MATHS", "value": 56694},
    {"id": 469, "name": "ELEMENT_0469", "category": "COMPUTER", "value": 78734},
    {"id": 470, "name": "ELEMENT_0470", "category": "PROGRAMMING", "value": 2959},
    {"id": 471, "name": "ELEMENT_0471", "category": "GENERAL", "value": 56477},
    {"id": 472, "name": "ELEMENT_0472", "category": "PYTHON", "value": 28850},
    {"id": 473, "name": "ELEMENT_0473", "category": "GAMING", "value": 82599},
    {"id": 474, "name": "ELEMENT_0474", "category": "SCIENCE", "value": 21160},
    {"id": 475, "name": "ELEMENT_0475", "category": "TECHNOLOGY", "value": 22395},
    {"id": 476, "name": "ELEMENT_0476", "category": "MATHS", "value": 79052},
    {"id": 477, "name": "ELEMENT_0477", "category": "COMPUTER", "value": 45817},
    {"id": 478, "name": "ELEMENT_0478", "category": "PROGRAMMING", "value": 30785},
    {"id": 479, "name": "ELEMENT_0479", "category": "GENERAL", "value": 36292},
    {"id": 480, "name": "ELEMENT_0480", "category": "PYTHON", "value": 84082},
    {"id": 481, "name": "ELEMENT_0481", "category": "GAMING", "value": 55191},
    {"id": 482, "name": "ELEMENT_0482", "category": "SCIENCE", "value": 99697},
    {"id": 483, "name": "ELEMENT_0483", "category": "TECHNOLOGY", "value": 58949},
    {"id": 484, "name": "ELEMENT_0484", "category": "MATHS", "value": 33828},
    {"id": 485, "name": "ELEMENT_0485", "category": "COMPUTER", "value": 24192},
    {"id": 486, "name": "ELEMENT_0486", "category": "PROGRAMMING", "value": 71612},
    {"id": 487, "name": "ELEMENT_0487", "category": "GENERAL", "value": 43767},
    {"id": 488, "name": "ELEMENT_0488", "category": "PYTHON", "value": 2645},
    {"id": 489, "name": "ELEMENT_0489", "category": "GAMING", "value": 2689},
    {"id": 490, "name": "ELEMENT_0490", "category": "SCIENCE", "value": 14300},
    {"id": 491, "name": "ELEMENT_0491", "category": "TECHNOLOGY", "value": 48747},
    {"id": 492, "name": "ELEMENT_0492", "category": "MATHS", "value": 78093},
    {"id": 493, "name": "ELEMENT_0493", "category": "COMPUTER", "value": 11603},
    {"id": 494, "name": "ELEMENT_0494", "category": "PROGRAMMING", "value": 798},
    {"id": 495, "name": "ELEMENT_0495", "category": "GENERAL", "value": 74337},
    {"id": 496, "name": "ELEMENT_0496", "category": "PYTHON", "value": 34475},
    {"id": 497, "name": "ELEMENT_0497", "category": "GAMING", "value": 72068},
    {"id": 498, "name": "ELEMENT_0498", "category": "SCIENCE", "value": 71492},
    {"id": 499, "name": "ELEMENT_0499", "category": "TECHNOLOGY", "value": 5790},
    {"id": 500, "name": "ELEMENT_0500", "category": "MATHS", "value": 72517},
    {"id": 501, "name": "ELEMENT_0501", "category": "COMPUTER", "value": 7589},
    {"id": 502, "name": "ELEMENT_0502", "category": "PROGRAMMING", "value": 63715},
    {"id": 503, "name": "ELEMENT_0503", "category": "GENERAL", "value": 5144},
    {"id": 504, "name": "ELEMENT_0504", "category": "PYTHON", "value": 26170},
    {"id": 505, "name": "ELEMENT_0505", "category": "GAMING", "value": 53658},
    {"id": 506, "name": "ELEMENT_0506", "category": "SCIENCE", "value": 95513},
    {"id": 507, "name": "ELEMENT_0507", "category": "TECHNOLOGY", "value": 96778},
    {"id": 508, "name": "ELEMENT_0508", "category": "MATHS", "value": 25293},
    {"id": 509, "name": "ELEMENT_0509", "category": "COMPUTER", "value": 20237},
    {"id": 510, "name": "ELEMENT_0510", "category": "PROGRAMMING", "value": 19366},
    {"id": 511, "name": "ELEMENT_0511", "category": "GENERAL", "value": 58759},
    {"id": 512, "name": "ELEMENT_0512", "category": "PYTHON", "value": 4785},
    {"id": 513, "name": "ELEMENT_0513", "category": "GAMING", "value": 39592},
    {"id": 514, "name": "ELEMENT_0514", "category": "SCIENCE", "value": 5117},
    {"id": 515, "name": "ELEMENT_0515", "category": "TECHNOLOGY", "value": 44204},
    {"id": 516, "name": "ELEMENT_0516", "category": "MATHS", "value": 76992},
    {"id": 517, "name": "ELEMENT_0517", "category": "COMPUTER", "value": 57207},
    {"id": 518, "name": "ELEMENT_0518", "category": "PROGRAMMING", "value": 2360},
    {"id": 519, "name": "ELEMENT_0519", "category": "GENERAL", "value": 16679},
    {"id": 520, "name": "ELEMENT_0520", "category": "PYTHON", "value": 57098},
    {"id": 521, "name": "ELEMENT_0521", "category": "GAMING", "value": 80720},
    {"id": 522, "name": "ELEMENT_0522", "category": "SCIENCE", "value": 21179},
    {"id": 523, "name": "ELEMENT_0523", "category": "TECHNOLOGY", "value": 6698},
    {"id": 524, "name": "ELEMENT_0524", "category": "MATHS", "value": 71740},
    {"id": 525, "name": "ELEMENT_0525", "category": "COMPUTER", "value": 21766},
    {"id": 526, "name": "ELEMENT_0526", "category": "PROGRAMMING", "value": 94718},
    {"id": 527, "name": "ELEMENT_0527", "category": "GENERAL", "value": 79716},
    {"id": 528, "name": "ELEMENT_0528", "category": "PYTHON", "value": 22153},
    {"id": 529, "name": "ELEMENT_0529", "category": "GAMING", "value": 14064},
    {"id": 530, "name": "ELEMENT_0530", "category": "SCIENCE", "value": 31835},
    {"id": 531, "name": "ELEMENT_0531", "category": "TECHNOLOGY", "value": 12929},
    {"id": 532, "name": "ELEMENT_0532", "category": "MATHS", "value": 28225},
    {"id": 533, "name": "ELEMENT_0533", "category": "COMPUTER", "value": 97916},
    {"id": 534, "name": "ELEMENT_0534", "category": "PROGRAMMING", "value": 15795},
    {"id": 535, "name": "ELEMENT_0535", "category": "GENERAL", "value": 31403},
    {"id": 536, "name": "ELEMENT_0536", "category": "PYTHON", "value": 36503},
    {"id": 537, "name": "ELEMENT_0537", "category": "GAMING", "value": 83766},
    {"id": 538, "name": "ELEMENT_0538", "category": "SCIENCE", "value": 48078},
    {"id": 539, "name": "ELEMENT_0539", "category": "TECHNOLOGY", "value": 60195},
    {"id": 540, "name": "ELEMENT_0540", "category": "MATHS", "value": 25122},
    {"id": 541, "name": "ELEMENT_0541", "category": "COMPUTER", "value": 27418},
    {"id": 542, "name": "ELEMENT_0542", "category": "PROGRAMMING", "value": 80379},
    {"id": 543, "name": "ELEMENT_0543", "category": "GENERAL", "value": 45181},
    {"id": 544, "name": "ELEMENT_0544", "category": "PYTHON", "value": 88164},
    {"id": 545, "name": "ELEMENT_0545", "category": "GAMING", "value": 80140},
    {"id": 546, "name": "ELEMENT_0546", "category": "SCIENCE", "value": 32087},
    {"id": 547, "name": "ELEMENT_0547", "category": "TECHNOLOGY", "value": 12956},
    {"id": 548, "name": "ELEMENT_0548", "category": "MATHS", "value": 25901},
    {"id": 549, "name": "ELEMENT_0549", "category": "COMPUTER", "value": 5519},
    {"id": 550, "name": "ELEMENT_0550", "category": "PROGRAMMING", "value": 50289},
    {"id": 551, "name": "ELEMENT_0551", "category": "GENERAL", "value": 33998},
    {"id": 552, "name": "ELEMENT_0552", "category": "PYTHON", "value": 76750},
    {"id": 553, "name": "ELEMENT_0553", "category": "GAMING", "value": 32768},
    {"id": 554, "name": "ELEMENT_0554", "category": "SCIENCE", "value": 33183},
    {"id": 555, "name": "ELEMENT_0555", "category": "TECHNOLOGY", "value": 57705},
    {"id": 556, "name": "ELEMENT_0556", "category": "MATHS", "value": 40471},
    {"id": 557, "name": "ELEMENT_0557", "category": "COMPUTER", "value": 38165},
    {"id": 558, "name": "ELEMENT_0558", "category": "PROGRAMMING", "value": 54512},
    {"id": 559, "name": "ELEMENT_0559", "category": "GENERAL", "value": 40825},
    {"id": 560, "name": "ELEMENT_0560", "category": "PYTHON", "value": 63757},
    {"id": 561, "name": "ELEMENT_0561", "category": "GAMING", "value": 9753},
    {"id": 562, "name": "ELEMENT_0562", "category": "SCIENCE", "value": 1084},
    {"id": 563, "name": "ELEMENT_0563", "category": "TECHNOLOGY", "value": 33869},
    {"id": 564, "name": "ELEMENT_0564", "category": "MATHS", "value": 77380},
    {"id": 565, "name": "ELEMENT_0565", "category": "COMPUTER", "value": 72431},
    {"id": 566, "name": "ELEMENT_0566", "category": "PROGRAMMING", "value": 79436},
    {"id": 567, "name": "ELEMENT_0567", "category": "GENERAL", "value": 83897},
    {"id": 568, "name": "ELEMENT_0568", "category": "PYTHON", "value": 43437},
    {"id": 569, "name": "ELEMENT_0569", "category": "GAMING", "value": 48549},
    {"id": 570, "name": "ELEMENT_0570", "category": "SCIENCE", "value": 894},
    {"id": 571, "name": "ELEMENT_0571", "category": "TECHNOLOGY", "value": 49},
    {"id": 572, "name": "ELEMENT_0572", "category": "MATHS", "value": 44258},
    {"id": 573, "name": "ELEMENT_0573", "category": "COMPUTER", "value": 6499},
    {"id": 574, "name": "ELEMENT_0574", "category": "PROGRAMMING", "value": 17844},
    {"id": 575, "name": "ELEMENT_0575", "category": "GENERAL", "value": 61414},
    {"id": 576, "name": "ELEMENT_0576", "category": "PYTHON", "value": 91440},
    {"id": 577, "name": "ELEMENT_0577", "category": "GAMING", "value": 93146},
    {"id": 578, "name": "ELEMENT_0578", "category": "SCIENCE", "value": 39843},
    {"id": 579, "name": "ELEMENT_0579", "category": "TECHNOLOGY", "value": 30197},
    {"id": 580, "name": "ELEMENT_0580", "category": "MATHS", "value": 3092},
    {"id": 581, "name": "ELEMENT_0581", "category": "COMPUTER", "value": 93846},
    {"id": 582, "name": "ELEMENT_0582", "category": "PROGRAMMING", "value": 71894},
    {"id": 583, "name": "ELEMENT_0583", "category": "GENERAL", "value": 61719},
    {"id": 584, "name": "ELEMENT_0584", "category": "PYTHON", "value": 64840},
    {"id": 585, "name": "ELEMENT_0585", "category": "GAMING", "value": 7737},
    {"id": 586, "name": "ELEMENT_0586", "category": "SCIENCE", "value": 27300},
    {"id": 587, "name": "ELEMENT_0587", "category": "TECHNOLOGY", "value": 87670},
    {"id": 588, "name": "ELEMENT_0588", "category": "MATHS", "value": 97465},
    {"id": 589, "name": "ELEMENT_0589", "category": "COMPUTER", "value": 16351},
    {"id": 590, "name": "ELEMENT_0590", "category": "PROGRAMMING", "value": 3242},
    {"id": 591, "name": "ELEMENT_0591", "category": "GENERAL", "value": 2369},
    {"id": 592, "name": "ELEMENT_0592", "category": "PYTHON", "value": 72762},
    {"id": 593, "name": "ELEMENT_0593", "category": "GAMING", "value": 39359},
    {"id": 594, "name": "ELEMENT_0594", "category": "SCIENCE", "value": 19210},
    {"id": 595, "name": "ELEMENT_0595", "category": "TECHNOLOGY", "value": 98677},
    {"id": 596, "name": "ELEMENT_0596", "category": "MATHS", "value": 38002},
    {"id": 597, "name": "ELEMENT_0597", "category": "COMPUTER", "value": 70929},
    {"id": 598, "name": "ELEMENT_0598", "category": "PROGRAMMING", "value": 11569},
    {"id": 599, "name": "ELEMENT_0599", "category": "GENERAL", "value": 20215},
    {"id": 600, "name": "ELEMENT_0600", "category": "PYTHON", "value": 61733},
    {"id": 601, "name": "ELEMENT_0601", "category": "GAMING", "value": 48023},
    {"id": 602, "name": "ELEMENT_0602", "category": "SCIENCE", "value": 84712},
    {"id": 603, "name": "ELEMENT_0603", "category": "TECHNOLOGY", "value": 72453},
    {"id": 604, "name": "ELEMENT_0604", "category": "MATHS", "value": 53469},
    {"id": 605, "name": "ELEMENT_0605", "category": "COMPUTER", "value": 49699},
    {"id": 606, "name": "ELEMENT_0606", "category": "PROGRAMMING", "value": 53720},
    {"id": 607, "name": "ELEMENT_0607", "category": "GENERAL", "value": 92911},
    {"id": 608, "name": "ELEMENT_0608", "category": "PYTHON", "value": 29901},
    {"id": 609, "name": "ELEMENT_0609", "category": "GAMING", "value": 88696},
    {"id": 610, "name": "ELEMENT_0610", "category": "SCIENCE", "value": 8443},
    {"id": 611, "name": "ELEMENT_0611", "category": "TECHNOLOGY", "value": 68446},
    {"id": 612, "name": "ELEMENT_0612", "category": "MATHS", "value": 92185},
    {"id": 613, "name": "ELEMENT_0613", "category": "COMPUTER", "value": 67756},
    {"id": 614, "name": "ELEMENT_0614", "category": "PROGRAMMING", "value": 80063},
    {"id": 615, "name": "ELEMENT_0615", "category": "GENERAL", "value": 46479},
    {"id": 616, "name": "ELEMENT_0616", "category": "PYTHON", "value": 75959},
    {"id": 617, "name": "ELEMENT_0617", "category": "GAMING", "value": 36852},
    {"id": 618, "name": "ELEMENT_0618", "category": "SCIENCE", "value": 99280},
    {"id": 619, "name": "ELEMENT_0619", "category": "TECHNOLOGY", "value": 34078},
    {"id": 620, "name": "ELEMENT_0620", "category": "MATHS", "value": 51670},
    {"id": 621, "name": "ELEMENT_0621", "category": "COMPUTER", "value": 60306},
    {"id": 622, "name": "ELEMENT_0622", "category": "PROGRAMMING", "value": 99504},
    {"id": 623, "name": "ELEMENT_0623", "category": "GENERAL", "value": 91058},
    {"id": 624, "name": "ELEMENT_0624", "category": "PYTHON", "value": 94607},
    {"id": 625, "name": "ELEMENT_0625", "category": "GAMING", "value": 99982},
    {"id": 626, "name": "ELEMENT_0626", "category": "SCIENCE", "value": 15521},
    {"id": 627, "name": "ELEMENT_0627", "category": "TECHNOLOGY", "value": 76506},
    {"id": 628, "name": "ELEMENT_0628", "category": "MATHS", "value": 32713},
    {"id": 629, "name": "ELEMENT_0629", "category": "COMPUTER", "value": 78121},
    {"id": 630, "name": "ELEMENT_0630", "category": "PROGRAMMING", "value": 50121},
    {"id": 631, "name": "ELEMENT_0631", "category": "GENERAL", "value": 89815},
    {"id": 632, "name": "ELEMENT_0632", "category": "PYTHON", "value": 15285},
    {"id": 633, "name": "ELEMENT_0633", "category": "GAMING", "value": 31568},
    {"id": 634, "name": "ELEMENT_0634", "category": "SCIENCE", "value": 30486},
    {"id": 635, "name": "ELEMENT_0635", "category": "TECHNOLOGY", "value": 94006},
    {"id": 636, "name": "ELEMENT_0636", "category": "MATHS", "value": 5353},
    {"id": 637, "name": "ELEMENT_0637", "category": "COMPUTER", "value": 11759},
    {"id": 638, "name": "ELEMENT_0638", "category": "PROGRAMMING", "value": 35773},
    {"id": 639, "name": "ELEMENT_0639", "category": "GENERAL", "value": 32462},
    {"id": 640, "name": "ELEMENT_0640", "category": "PYTHON", "value": 20828},
    {"id": 641, "name": "ELEMENT_0641", "category": "GAMING", "value": 65825},
    {"id": 642, "name": "ELEMENT_0642", "category": "SCIENCE", "value": 10716},
    {"id": 643, "name": "ELEMENT_0643", "category": "TECHNOLOGY", "value": 35533},
    {"id": 644, "name": "ELEMENT_0644", "category": "MATHS", "value": 85520},
    {"id": 645, "name": "ELEMENT_0645", "category": "COMPUTER", "value": 86742},
    {"id": 646, "name": "ELEMENT_0646", "category": "PROGRAMMING", "value": 96325},
    {"id": 647, "name": "ELEMENT_0647", "category": "GENERAL", "value": 34337},
    {"id": 648, "name": "ELEMENT_0648", "category": "PYTHON", "value": 68621},
    {"id": 649, "name": "ELEMENT_0649", "category": "GAMING", "value": 20771},
    {"id": 650, "name": "ELEMENT_0650", "category": "SCIENCE", "value": 64496},
    {"id": 651, "name": "ELEMENT_0651", "category": "TECHNOLOGY", "value": 69673},
    {"id": 652, "name": "ELEMENT_0652", "category": "MATHS", "value": 89278},
    {"id": 653, "name": "ELEMENT_0653", "category": "COMPUTER", "value": 92850},
    {"id": 654, "name": "ELEMENT_0654", "category": "PROGRAMMING", "value": 66399},
    {"id": 655, "name": "ELEMENT_0655", "category": "GENERAL", "value": 50583},
    {"id": 656, "name": "ELEMENT_0656", "category": "PYTHON", "value": 12772},
    {"id": 657, "name": "ELEMENT_0657", "category": "GAMING", "value": 47494},
    {"id": 658, "name": "ELEMENT_0658", "category": "SCIENCE", "value": 62163},
    {"id": 659, "name": "ELEMENT_0659", "category": "TECHNOLOGY", "value": 17581},
    {"id": 660, "name": "ELEMENT_0660", "category": "MATHS", "value": 75039},
    {"id": 661, "name": "ELEMENT_0661", "category": "COMPUTER", "value": 23649},
    {"id": 662, "name": "ELEMENT_0662", "category": "PROGRAMMING", "value": 34069},
    {"id": 663, "name": "ELEMENT_0663", "category": "GENERAL", "value": 60791},
    {"id": 664, "name": "ELEMENT_0664", "category": "PYTHON", "value": 73740},
    {"id": 665, "name": "ELEMENT_0665", "category": "GAMING", "value": 28437},
    {"id": 666, "name": "ELEMENT_0666", "category": "SCIENCE", "value": 1461},
    {"id": 667, "name": "ELEMENT_0667", "category": "TECHNOLOGY", "value": 18201},
    {"id": 668, "name": "ELEMENT_0668", "category": "MATHS", "value": 79828},
    {"id": 669, "name": "ELEMENT_0669", "category": "COMPUTER", "value": 29441},
    {"id": 670, "name": "ELEMENT_0670", "category": "PROGRAMMING", "value": 36386},
    {"id": 671, "name": "ELEMENT_0671", "category": "GENERAL", "value": 5443},
    {"id": 672, "name": "ELEMENT_0672", "category": "PYTHON", "value": 48953},
    {"id": 673, "name": "ELEMENT_0673", "category": "GAMING", "value": 58623},
    {"id": 674, "name": "ELEMENT_0674", "category": "SCIENCE", "value": 54106},
    {"id": 675, "name": "ELEMENT_0675", "category": "TECHNOLOGY", "value": 44700},
    {"id": 676, "name": "ELEMENT_0676", "category": "MATHS", "value": 25138},
    {"id": 677, "name": "ELEMENT_0677", "category": "COMPUTER", "value": 35103},
    {"id": 678, "name": "ELEMENT_0678", "category": "PROGRAMMING", "value": 55038},
    {"id": 679, "name": "ELEMENT_0679", "category": "GENERAL", "value": 92717},
    {"id": 680, "name": "ELEMENT_0680", "category": "PYTHON", "value": 1874},
    {"id": 681, "name": "ELEMENT_0681", "category": "GAMING", "value": 73480},
    {"id": 682, "name": "ELEMENT_0682", "category": "SCIENCE", "value": 60953},
    {"id": 683, "name": "ELEMENT_0683", "category": "TECHNOLOGY", "value": 15840},
    {"id": 684, "name": "ELEMENT_0684", "category": "MATHS", "value": 99172},
    {"id": 685, "name": "ELEMENT_0685", "category": "COMPUTER", "value": 73841},
    {"id": 686, "name": "ELEMENT_0686", "category": "PROGRAMMING", "value": 83493},
    {"id": 687, "name": "ELEMENT_0687", "category": "GENERAL", "value": 45452},
    {"id": 688, "name": "ELEMENT_0688", "category": "PYTHON", "value": 70323},
    {"id": 689, "name": "ELEMENT_0689", "category": "GAMING", "value": 91315},
    {"id": 690, "name": "ELEMENT_0690", "category": "SCIENCE", "value": 6620},
    {"id": 691, "name": "ELEMENT_0691", "category": "TECHNOLOGY", "value": 59059},
    {"id": 692, "name": "ELEMENT_0692", "category": "MATHS", "value": 20296},
    {"id": 693, "name": "ELEMENT_0693", "category": "COMPUTER", "value": 44868},
    {"id": 694, "name": "ELEMENT_0694", "category": "PROGRAMMING", "value": 77702},
    {"id": 695, "name": "ELEMENT_0695", "category": "GENERAL", "value": 86531},
    {"id": 696, "name": "ELEMENT_0696", "category": "PYTHON", "value": 58432},
    {"id": 697, "name": "ELEMENT_0697", "category": "GAMING", "value": 82883},
    {"id": 698, "name": "ELEMENT_0698", "category": "SCIENCE", "value": 29095},
    {"id": 699, "name": "ELEMENT_0699", "category": "TECHNOLOGY", "value": 57416},
    {"id": 700, "name": "ELEMENT_0700", "category": "MATHS", "value": 33930},
    {"id": 701, "name": "ELEMENT_0701", "category": "COMPUTER", "value": 3739},
    {"id": 702, "name": "ELEMENT_0702", "category": "PROGRAMMING", "value": 24642},
    {"id": 703, "name": "ELEMENT_0703", "category": "GENERAL", "value": 58260},
    {"id": 704, "name": "ELEMENT_0704", "category": "PYTHON", "value": 72245},
    {"id": 705, "name": "ELEMENT_0705", "category": "GAMING", "value": 56622},
    {"id": 706, "name": "ELEMENT_0706", "category": "SCIENCE", "value": 55473},
    {"id": 707, "name": "ELEMENT_0707", "category": "TECHNOLOGY", "value": 11897},
    {"id": 708, "name": "ELEMENT_0708", "category": "MATHS", "value": 4185},
    {"id": 709, "name": "ELEMENT_0709", "category": "COMPUTER", "value": 28511},
    {"id": 710, "name": "ELEMENT_0710", "category": "PROGRAMMING", "value": 86043},
    {"id": 711, "name": "ELEMENT_0711", "category": "GENERAL", "value": 51070},
    {"id": 712, "name": "ELEMENT_0712", "category": "PYTHON", "value": 72069},
    {"id": 713, "name": "ELEMENT_0713", "category": "GAMING", "value": 64629},
    {"id": 714, "name": "ELEMENT_0714", "category": "SCIENCE", "value": 19199},
    {"id": 715, "name": "ELEMENT_0715", "category": "TECHNOLOGY", "value": 32613},
    {"id": 716, "name": "ELEMENT_0716", "category": "MATHS", "value": 33986},
    {"id": 717, "name": "ELEMENT_0717", "category": "COMPUTER", "value": 49123},
    {"id": 718, "name": "ELEMENT_0718", "category": "PROGRAMMING", "value": 29542},
    {"id": 719, "name": "ELEMENT_0719", "category": "GENERAL", "value": 17227},
    {"id": 720, "name": "ELEMENT_0720", "category": "PYTHON", "value": 7503},
    {"id": 721, "name": "ELEMENT_0721", "category": "GAMING", "value": 75718},
    {"id": 722, "name": "ELEMENT_0722", "category": "SCIENCE", "value": 12583},
    {"id": 723, "name": "ELEMENT_0723", "category": "TECHNOLOGY", "value": 31180},
    {"id": 724, "name": "ELEMENT_0724", "category": "MATHS", "value": 77057},
    {"id": 725, "name": "ELEMENT_0725", "category": "COMPUTER", "value": 36131},
    {"id": 726, "name": "ELEMENT_0726", "category": "PROGRAMMING", "value": 50949},
    {"id": 727, "name": "ELEMENT_0727", "category": "GENERAL", "value": 78674},
    {"id": 728, "name": "ELEMENT_0728", "category": "PYTHON", "value": 16039},
    {"id": 729, "name": "ELEMENT_0729", "category": "GAMING", "value": 5996},
    {"id": 730, "name": "ELEMENT_0730", "category": "SCIENCE", "value": 70227},
    {"id": 731, "name": "ELEMENT_0731", "category": "TECHNOLOGY", "value": 56045},
    {"id": 732, "name": "ELEMENT_0732", "category": "MATHS", "value": 9018},
    {"id": 733, "name": "ELEMENT_0733", "category": "COMPUTER", "value": 54883},
    {"id": 734, "name": "ELEMENT_0734", "category": "PROGRAMMING", "value": 98250},
    {"id": 735, "name": "ELEMENT_0735", "category": "GENERAL", "value": 3372},
    {"id": 736, "name": "ELEMENT_0736", "category": "PYTHON", "value": 30974},
    {"id": 737, "name": "ELEMENT_0737", "category": "GAMING", "value": 85080},
    {"id": 738, "name": "ELEMENT_0738", "category": "SCIENCE", "value": 68696},
    {"id": 739, "name": "ELEMENT_0739", "category": "TECHNOLOGY", "value": 3973},
    {"id": 740, "name": "ELEMENT_0740", "category": "MATHS", "value": 76985},
    {"id": 741, "name": "ELEMENT_0741", "category": "COMPUTER", "value": 13511},
    {"id": 742, "name": "ELEMENT_0742", "category": "PROGRAMMING", "value": 1983},
    {"id": 743, "name": "ELEMENT_0743", "category": "GENERAL", "value": 1727},
    {"id": 744, "name": "ELEMENT_0744", "category": "PYTHON", "value": 59702},
    {"id": 745, "name": "ELEMENT_0745", "category": "GAMING", "value": 14548},
    {"id": 746, "name": "ELEMENT_0746", "category": "SCIENCE", "value": 33003},
    {"id": 747, "name": "ELEMENT_0747", "category": "TECHNOLOGY", "value": 10696},
    {"id": 748, "name": "ELEMENT_0748", "category": "MATHS", "value": 26583},
    {"id": 749, "name": "ELEMENT_0749", "category": "COMPUTER", "value": 59355},
    {"id": 750, "name": "ELEMENT_0750", "category": "PROGRAMMING", "value": 70019},
    {"id": 751, "name": "ELEMENT_0751", "category": "GENERAL", "value": 19025},
    {"id": 752, "name": "ELEMENT_0752", "category": "PYTHON", "value": 1720},
    {"id": 753, "name": "ELEMENT_0753", "category": "GAMING", "value": 3646},
    {"id": 754, "name": "ELEMENT_0754", "category": "SCIENCE", "value": 44836},
    {"id": 755, "name": "ELEMENT_0755", "category": "TECHNOLOGY", "value": 19659},
    {"id": 756, "name": "ELEMENT_0756", "category": "MATHS", "value": 84196},
    {"id": 757, "name": "ELEMENT_0757", "category": "COMPUTER", "value": 17327},
    {"id": 758, "name": "ELEMENT_0758", "category": "PROGRAMMING", "value": 20742},
    {"id": 759, "name": "ELEMENT_0759", "category": "GENERAL", "value": 88596},
    {"id": 760, "name": "ELEMENT_0760", "category": "PYTHON", "value": 83688},
    {"id": 761, "name": "ELEMENT_0761", "category": "GAMING", "value": 14495},
    {"id": 762, "name": "ELEMENT_0762", "category": "SCIENCE", "value": 38786},
    {"id": 763, "name": "ELEMENT_0763", "category": "TECHNOLOGY", "value": 9836},
    {"id": 764, "name": "ELEMENT_0764", "category": "MATHS", "value": 44361},
    {"id": 765, "name": "ELEMENT_0765", "category": "COMPUTER", "value": 65090},
    {"id": 766, "name": "ELEMENT_0766", "category": "PROGRAMMING", "value": 2655},
    {"id": 767, "name": "ELEMENT_0767", "category": "GENERAL", "value": 51687},
    {"id": 768, "name": "ELEMENT_0768", "category": "PYTHON", "value": 11850},
    {"id": 769, "name": "ELEMENT_0769", "category": "GAMING", "value": 17159},
    {"id": 770, "name": "ELEMENT_0770", "category": "SCIENCE", "value": 39909},
    {"id": 771, "name": "ELEMENT_0771", "category": "TECHNOLOGY", "value": 97038},
    {"id": 772, "name": "ELEMENT_0772", "category": "MATHS", "value": 80967},
    {"id": 773, "name": "ELEMENT_0773", "category": "COMPUTER", "value": 11773},
    {"id": 774, "name": "ELEMENT_0774", "category": "PROGRAMMING", "value": 55188},
    {"id": 775, "name": "ELEMENT_0775", "category": "GENERAL", "value": 4973},
    {"id": 776, "name": "ELEMENT_0776", "category": "PYTHON", "value": 64855},
    {"id": 777, "name": "ELEMENT_0777", "category": "GAMING", "value": 70860},
    {"id": 778, "name": "ELEMENT_0778", "category": "SCIENCE", "value": 90291},
    {"id": 779, "name": "ELEMENT_0779", "category": "TECHNOLOGY", "value": 41963},
    {"id": 780, "name": "ELEMENT_0780", "category": "MATHS", "value": 10328},
    {"id": 781, "name": "ELEMENT_0781", "category": "COMPUTER", "value": 59268},
    {"id": 782, "name": "ELEMENT_0782", "category": "PROGRAMMING", "value": 98896},
    {"id": 783, "name": "ELEMENT_0783", "category": "GENERAL", "value": 24764},
    {"id": 784, "name": "ELEMENT_0784", "category": "PYTHON", "value": 49082},
    {"id": 785, "name": "ELEMENT_0785", "category": "GAMING", "value": 73202},
    {"id": 786, "name": "ELEMENT_0786", "category": "SCIENCE", "value": 34939},
    {"id": 787, "name": "ELEMENT_0787", "category": "TECHNOLOGY", "value": 1915},
    {"id": 788, "name": "ELEMENT_0788", "category": "MATHS", "value": 93630},
    {"id": 789, "name": "ELEMENT_0789", "category": "COMPUTER", "value": 95331},
    {"id": 790, "name": "ELEMENT_0790", "category": "PROGRAMMING", "value": 29234},
    {"id": 791, "name": "ELEMENT_0791", "category": "GENERAL", "value": 79823},
    {"id": 792, "name": "ELEMENT_0792", "category": "PYTHON", "value": 67117},
    {"id": 793, "name": "ELEMENT_0793", "category": "GAMING", "value": 63307},
    {"id": 794, "name": "ELEMENT_0794", "category": "SCIENCE", "value": 5117},
    {"id": 795, "name": "ELEMENT_0795", "category": "TECHNOLOGY", "value": 65584},
    {"id": 796, "name": "ELEMENT_0796", "category": "MATHS", "value": 60543},
    {"id": 797, "name": "ELEMENT_0797", "category": "COMPUTER", "value": 17711},
    {"id": 798, "name": "ELEMENT_0798", "category": "PROGRAMMING", "value": 72299},
    {"id": 799, "name": "ELEMENT_0799", "category": "GENERAL", "value": 61582},
    {"id": 800, "name": "ELEMENT_0800", "category": "PYTHON", "value": 61532},
    {"id": 801, "name": "ELEMENT_0801", "category": "GAMING", "value": 88330},
    {"id": 802, "name": "ELEMENT_0802", "category": "SCIENCE", "value": 98757},
    {"id": 803, "name": "ELEMENT_0803", "category": "TECHNOLOGY", "value": 99038},
    {"id": 804, "name": "ELEMENT_0804", "category": "MATHS", "value": 9710},
    {"id": 805, "name": "ELEMENT_0805", "category": "COMPUTER", "value": 31015},
    {"id": 806, "name": "ELEMENT_0806", "category": "PROGRAMMING", "value": 27717},
    {"id": 807, "name": "ELEMENT_0807", "category": "GENERAL", "value": 90801},
    {"id": 808, "name": "ELEMENT_0808", "category": "PYTHON", "value": 99726},
    {"id": 809, "name": "ELEMENT_0809", "category": "GAMING", "value": 25809},
    {"id": 810, "name": "ELEMENT_0810", "category": "SCIENCE", "value": 5038},
    {"id": 811, "name": "ELEMENT_0811", "category": "TECHNOLOGY", "value": 42664},
    {"id": 812, "name": "ELEMENT_0812", "category": "MATHS", "value": 6234},
    {"id": 813, "name": "ELEMENT_0813", "category": "COMPUTER", "value": 91924},
    {"id": 814, "name": "ELEMENT_0814", "category": "PROGRAMMING", "value": 76106},
    {"id": 815, "name": "ELEMENT_0815", "category": "GENERAL", "value": 89628},
    {"id": 816, "name": "ELEMENT_0816", "category": "PYTHON", "value": 92884},
    {"id": 817, "name": "ELEMENT_0817", "category": "GAMING", "value": 297},
    {"id": 818, "name": "ELEMENT_0818", "category": "SCIENCE", "value": 73966},
    {"id": 819, "name": "ELEMENT_0819", "category": "TECHNOLOGY", "value": 42032},
    {"id": 820, "name": "ELEMENT_0820", "category": "MATHS", "value": 64034},
    {"id": 821, "name": "ELEMENT_0821", "category": "COMPUTER", "value": 80208},
    {"id": 822, "name": "ELEMENT_0822", "category": "PROGRAMMING", "value": 95375},
    {"id": 823, "name": "ELEMENT_0823", "category": "GENERAL", "value": 10394},
    {"id": 824, "name": "ELEMENT_0824", "category": "PYTHON", "value": 3694},
    {"id": 825, "name": "ELEMENT_0825", "category": "GAMING", "value": 4362},
    {"id": 826, "name": "ELEMENT_0826", "category": "SCIENCE", "value": 61185},
    {"id": 827, "name": "ELEMENT_0827", "category": "TECHNOLOGY", "value": 31732},
    {"id": 828, "name": "ELEMENT_0828", "category": "MATHS", "value": 76025},
    {"id": 829, "name": "ELEMENT_0829", "category": "COMPUTER", "value": 26685},
    {"id": 830, "name": "ELEMENT_0830", "category": "PROGRAMMING", "value": 84618},
    {"id": 831, "name": "ELEMENT_0831", "category": "GENERAL", "value": 7493},
    {"id": 832, "name": "ELEMENT_0832", "category": "PYTHON", "value": 68171},
    {"id": 833, "name": "ELEMENT_0833", "category": "GAMING", "value": 14593},
    {"id": 834, "name": "ELEMENT_0834", "category": "SCIENCE", "value": 2214},
    {"id": 835, "name": "ELEMENT_0835", "category": "TECHNOLOGY", "value": 50292},
    {"id": 836, "name": "ELEMENT_0836", "category": "MATHS", "value": 81037},
    {"id": 837, "name": "ELEMENT_0837", "category": "COMPUTER", "value": 10352},
    {"id": 838, "name": "ELEMENT_0838", "category": "PROGRAMMING", "value": 13962},
    {"id": 839, "name": "ELEMENT_0839", "category": "GENERAL", "value": 53121},
    {"id": 840, "name": "ELEMENT_0840", "category": "PYTHON", "value": 54910},
    {"id": 841, "name": "ELEMENT_0841", "category": "GAMING", "value": 44237},
    {"id": 842, "name": "ELEMENT_0842", "category": "SCIENCE", "value": 91543},
    {"id": 843, "name": "ELEMENT_0843", "category": "TECHNOLOGY", "value": 46183},
    {"id": 844, "name": "ELEMENT_0844", "category": "MATHS", "value": 27028},
    {"id": 845, "name": "ELEMENT_0845", "category": "COMPUTER", "value": 90746},
    {"id": 846, "name": "ELEMENT_0846", "category": "PROGRAMMING", "value": 92409},
    {"id": 847, "name": "ELEMENT_0847", "category": "GENERAL", "value": 58896},
    {"id": 848, "name": "ELEMENT_0848", "category": "PYTHON", "value": 82197},
    {"id": 849, "name": "ELEMENT_0849", "category": "GAMING", "value": 25947},
    {"id": 850, "name": "ELEMENT_0850", "category": "SCIENCE", "value": 30357},
    {"id": 851, "name": "ELEMENT_0851", "category": "TECHNOLOGY", "value": 77536},
    {"id": 852, "name": "ELEMENT_0852", "category": "MATHS", "value": 44084},
    {"id": 853, "name": "ELEMENT_0853", "category": "COMPUTER", "value": 15786},
    {"id": 854, "name": "ELEMENT_0854", "category": "PROGRAMMING", "value": 19810},
    {"id": 855, "name": "ELEMENT_0855", "category": "GENERAL", "value": 24780},
    {"id": 856, "name": "ELEMENT_0856", "category": "PYTHON", "value": 46862},
    {"id": 857, "name": "ELEMENT_0857", "category": "GAMING", "value": 76681},
    {"id": 858, "name": "ELEMENT_0858", "category": "SCIENCE", "value": 18122},
    {"id": 859, "name": "ELEMENT_0859", "category": "TECHNOLOGY", "value": 29755},
    {"id": 860, "name": "ELEMENT_0860", "category": "MATHS", "value": 10868},
    {"id": 861, "name": "ELEMENT_0861", "category": "COMPUTER", "value": 48337},
    {"id": 862, "name": "ELEMENT_0862", "category": "PROGRAMMING", "value": 63142},
    {"id": 863, "name": "ELEMENT_0863", "category": "GENERAL", "value": 17984},
    {"id": 864, "name": "ELEMENT_0864", "category": "PYTHON", "value": 53818},
    {"id": 865, "name": "ELEMENT_0865", "category": "GAMING", "value": 72028},
    {"id": 866, "name": "ELEMENT_0866", "category": "SCIENCE", "value": 46298},
    {"id": 867, "name": "ELEMENT_0867", "category": "TECHNOLOGY", "value": 66704},
    {"id": 868, "name": "ELEMENT_0868", "category": "MATHS", "value": 83538},
    {"id": 869, "name": "ELEMENT_0869", "category": "COMPUTER", "value": 10130},
    {"id": 870, "name": "ELEMENT_0870", "category": "PROGRAMMING", "value": 74530},
    {"id": 871, "name": "ELEMENT_0871", "category": "GENERAL", "value": 30001},
    {"id": 872, "name": "ELEMENT_0872", "category": "PYTHON", "value": 29221},
    {"id": 873, "name": "ELEMENT_0873", "category": "GAMING", "value": 14245},
    {"id": 874, "name": "ELEMENT_0874", "category": "SCIENCE", "value": 25074},
    {"id": 875, "name": "ELEMENT_0875", "category": "TECHNOLOGY", "value": 52599},
    {"id": 876, "name": "ELEMENT_0876", "category": "MATHS", "value": 88886},
    {"id": 877, "name": "ELEMENT_0877", "category": "COMPUTER", "value": 72642},
    {"id": 878, "name": "ELEMENT_0878", "category": "PROGRAMMING", "value": 38067},
    {"id": 879, "name": "ELEMENT_0879", "category": "GENERAL", "value": 93928},
    {"id": 880, "name": "ELEMENT_0880", "category": "PYTHON", "value": 62058},
    {"id": 881, "name": "ELEMENT_0881", "category": "GAMING", "value": 85858},
    {"id": 882, "name": "ELEMENT_0882", "category": "SCIENCE", "value": 39739},
    {"id": 883, "name": "ELEMENT_0883", "category": "TECHNOLOGY", "value": 54275},
    {"id": 884, "name": "ELEMENT_0884", "category": "MATHS", "value": 97499},
    {"id": 885, "name": "ELEMENT_0885", "category": "COMPUTER", "value": 32604},
    {"id": 886, "name": "ELEMENT_0886", "category": "PROGRAMMING", "value": 65042},
    {"id": 887, "name": "ELEMENT_0887", "category": "GENERAL", "value": 99570},
    {"id": 888, "name": "ELEMENT_0888", "category": "PYTHON", "value": 56324},
    {"id": 889, "name": "ELEMENT_0889", "category": "GAMING", "value": 35260},
    {"id": 890, "name": "ELEMENT_0890", "category": "SCIENCE", "value": 96653},
    {"id": 891, "name": "ELEMENT_0891", "category": "TECHNOLOGY", "value": 81155},
    {"id": 892, "name": "ELEMENT_0892", "category": "MATHS", "value": 37701},
    {"id": 893, "name": "ELEMENT_0893", "category": "COMPUTER", "value": 59902},
    {"id": 894, "name": "ELEMENT_0894", "category": "PROGRAMMING", "value": 44525},
    {"id": 895, "name": "ELEMENT_0895", "category": "GENERAL", "value": 11807},
    {"id": 896, "name": "ELEMENT_0896", "category": "PYTHON", "value": 19127},
    {"id": 897, "name": "ELEMENT_0897", "category": "GAMING", "value": 91225},
    {"id": 898, "name": "ELEMENT_0898", "category": "SCIENCE", "value": 6680},
    {"id": 899, "name": "ELEMENT_0899", "category": "TECHNOLOGY", "value": 36741},
    {"id": 900, "name": "ELEMENT_0900", "category": "MATHS", "value": 18300},
    {"id": 901, "name": "ELEMENT_0901", "category": "COMPUTER", "value": 57473},
    {"id": 902, "name": "ELEMENT_0902", "category": "PROGRAMMING", "value": 32889},
    {"id": 903, "name": "ELEMENT_0903", "category": "GENERAL", "value": 52124},
    {"id": 904, "name": "ELEMENT_0904", "category": "PYTHON", "value": 27206},
    {"id": 905, "name": "ELEMENT_0905", "category": "GAMING", "value": 3420},
    {"id": 906, "name": "ELEMENT_0906", "category": "SCIENCE", "value": 37280},
    {"id": 907, "name": "ELEMENT_0907", "category": "TECHNOLOGY", "value": 58527},
    {"id": 908, "name": "ELEMENT_0908", "category": "MATHS", "value": 78389},
    {"id": 909, "name": "ELEMENT_0909", "category": "COMPUTER", "value": 21824},
    {"id": 910, "name": "ELEMENT_0910", "category": "PROGRAMMING", "value": 50848},
    {"id": 911, "name": "ELEMENT_0911", "category": "GENERAL", "value": 27159},
    {"id": 912, "name": "ELEMENT_0912", "category": "PYTHON", "value": 33443},
    {"id": 913, "name": "ELEMENT_0913", "category": "GAMING", "value": 99845},
    {"id": 914, "name": "ELEMENT_0914", "category": "SCIENCE", "value": 61150},
    {"id": 915, "name": "ELEMENT_0915", "category": "TECHNOLOGY", "value": 60608},
    {"id": 916, "name": "ELEMENT_0916", "category": "MATHS", "value": 66911},
    {"id": 917, "name": "ELEMENT_0917", "category": "COMPUTER", "value": 72235},
    {"id": 918, "name": "ELEMENT_0918", "category": "PROGRAMMING", "value": 91821},
    {"id": 919, "name": "ELEMENT_0919", "category": "GENERAL", "value": 15408},
    {"id": 920, "name": "ELEMENT_0920", "category": "PYTHON", "value": 62593},
    {"id": 921, "name": "ELEMENT_0921", "category": "GAMING", "value": 86952},
    {"id": 922, "name": "ELEMENT_0922", "category": "SCIENCE", "value": 40892},
    {"id": 923, "name": "ELEMENT_0923", "category": "TECHNOLOGY", "value": 92995},
    {"id": 924, "name": "ELEMENT_0924", "category": "MATHS", "value": 62551},
    {"id": 925, "name": "ELEMENT_0925", "category": "COMPUTER", "value": 83795},
    {"id": 926, "name": "ELEMENT_0926", "category": "PROGRAMMING", "value": 90873},
    {"id": 927, "name": "ELEMENT_0927", "category": "GENERAL", "value": 91098},
    {"id": 928, "name": "ELEMENT_0928", "category": "PYTHON", "value": 40553},
    {"id": 929, "name": "ELEMENT_0929", "category": "GAMING", "value": 56262},
    {"id": 930, "name": "ELEMENT_0930", "category": "SCIENCE", "value": 31615},
    {"id": 931, "name": "ELEMENT_0931", "category": "TECHNOLOGY", "value": 53180},
    {"id": 932, "name": "ELEMENT_0932", "category": "MATHS", "value": 19290},
    {"id": 933, "name": "ELEMENT_0933", "category": "COMPUTER", "value": 31452},
    {"id": 934, "name": "ELEMENT_0934", "category": "PROGRAMMING", "value": 39015},
    {"id": 935, "name": "ELEMENT_0935", "category": "GENERAL", "value": 12122},
    {"id": 936, "name": "ELEMENT_0936", "category": "PYTHON", "value": 77710},
    {"id": 937, "name": "ELEMENT_0937", "category": "GAMING", "value": 76890},
    {"id": 938, "name": "ELEMENT_0938", "category": "SCIENCE", "value": 18897},
    {"id": 939, "name": "ELEMENT_0939", "category": "TECHNOLOGY", "value": 10895},
    {"id": 940, "name": "ELEMENT_0940", "category": "MATHS", "value": 69052},
    {"id": 941, "name": "ELEMENT_0941", "category": "COMPUTER", "value": 70176},
    {"id": 942, "name": "ELEMENT_0942", "category": "PROGRAMMING", "value": 81771},
    {"id": 943, "name": "ELEMENT_0943", "category": "GENERAL", "value": 38657},
    {"id": 944, "name": "ELEMENT_0944", "category": "PYTHON", "value": 93242},
    {"id": 945, "name": "ELEMENT_0945", "category": "GAMING", "value": 74696},
    {"id": 946, "name": "ELEMENT_0946", "category": "SCIENCE", "value": 90384},
    {"id": 947, "name": "ELEMENT_0947", "category": "TECHNOLOGY", "value": 35491},
    {"id": 948, "name": "ELEMENT_0948", "category": "MATHS", "value": 36288},
    {"id": 949, "name": "ELEMENT_0949", "category": "COMPUTER", "value": 4244},
    {"id": 950, "name": "ELEMENT_0950", "category": "PROGRAMMING", "value": 99894},
    {"id": 951, "name": "ELEMENT_0951", "category": "GENERAL", "value": 41084},
    {"id": 952, "name": "ELEMENT_0952", "category": "PYTHON", "value": 70565},
    {"id": 953, "name": "ELEMENT_0953", "category": "GAMING", "value": 30810},
    {"id": 954, "name": "ELEMENT_0954", "category": "SCIENCE", "value": 41410},
    {"id": 955, "name": "ELEMENT_0955", "category": "TECHNOLOGY", "value": 59044},
    {"id": 956, "name": "ELEMENT_0956", "category": "MATHS", "value": 90579},
    {"id": 957, "name": "ELEMENT_0957", "category": "COMPUTER", "value": 88236},
    {"id": 958, "name": "ELEMENT_0958", "category": "PROGRAMMING", "value": 63729},
    {"id": 959, "name": "ELEMENT_0959", "category": "GENERAL", "value": 29235},
    {"id": 960, "name": "ELEMENT_0960", "category": "PYTHON", "value": 76738},
    {"id": 961, "name": "ELEMENT_0961", "category": "GAMING", "value": 93111},
    {"id": 962, "name": "ELEMENT_0962", "category": "SCIENCE", "value": 22283},
    {"id": 963, "name": "ELEMENT_0963", "category": "TECHNOLOGY", "value": 44040},
    {"id": 964, "name": "ELEMENT_0964", "category": "MATHS", "value": 97922},
    {"id": 965, "name": "ELEMENT_0965", "category": "COMPUTER", "value": 69095},
    {"id": 966, "name": "ELEMENT_0966", "category": "PROGRAMMING", "value": 64964},
    {"id": 967, "name": "ELEMENT_0967", "category": "GENERAL", "value": 48106},
    {"id": 968, "name": "ELEMENT_0968", "category": "PYTHON", "value": 69224},
    {"id": 969, "name": "ELEMENT_0969", "category": "GAMING", "value": 62152},
    {"id": 970, "name": "ELEMENT_0970", "category": "SCIENCE", "value": 4846},
    {"id": 971, "name": "ELEMENT_0971", "category": "TECHNOLOGY", "value": 24255},
    {"id": 972, "name": "ELEMENT_0972", "category": "MATHS", "value": 81576},
    {"id": 973, "name": "ELEMENT_0973", "category": "COMPUTER", "value": 18050},
    {"id": 974, "name": "ELEMENT_0974", "category": "PROGRAMMING", "value": 17038},
    {"id": 975, "name": "ELEMENT_0975", "category": "GENERAL", "value": 30584},
    {"id": 976, "name": "ELEMENT_0976", "category": "PYTHON", "value": 40972},
    {"id": 977, "name": "ELEMENT_0977", "category": "GAMING", "value": 30363},
    {"id": 978, "name": "ELEMENT_0978", "category": "SCIENCE", "value": 7380},
    {"id": 979, "name": "ELEMENT_0979", "category": "TECHNOLOGY", "value": 39667},
    {"id": 980, "name": "ELEMENT_0980", "category": "MATHS", "value": 28871},
    {"id": 981, "name": "ELEMENT_0981", "category": "COMPUTER", "value": 73341},
    {"id": 982, "name": "ELEMENT_0982", "category": "PROGRAMMING", "value": 44507},
    {"id": 983, "name": "ELEMENT_0983", "category": "GENERAL", "value": 61628},
    {"id": 984, "name": "ELEMENT_0984", "category": "PYTHON", "value": 69981},
    {"id": 985, "name": "ELEMENT_0985", "category": "GAMING", "value": 52731},
    {"id": 986, "name": "ELEMENT_0986", "category": "SCIENCE", "value": 12072},
    {"id": 987, "name": "ELEMENT_0987", "category": "TECHNOLOGY", "value": 71739},
    {"id": 988, "name": "ELEMENT_0988", "category": "MATHS", "value": 96736},
    {"id": 989, "name": "ELEMENT_0989", "category": "COMPUTER", "value": 72917},
    {"id": 990, "name": "ELEMENT_0990", "category": "PROGRAMMING", "value": 7458},
    {"id": 991, "name": "ELEMENT_0991", "category": "GENERAL", "value": 96488},
    {"id": 992, "name": "ELEMENT_0992", "category": "PYTHON", "value": 34334},
    {"id": 993, "name": "ELEMENT_0993", "category": "GAMING", "value": 40164},
    {"id": 994, "name": "ELEMENT_0994", "category": "SCIENCE", "value": 18933},
    {"id": 995, "name": "ELEMENT_0995", "category": "TECHNOLOGY", "value": 46536},
    {"id": 996, "name": "ELEMENT_0996", "category": "MATHS", "value": 79378},
    {"id": 997, "name": "ELEMENT_0997", "category": "COMPUTER", "value": 79260},
    {"id": 998, "name": "ELEMENT_0998", "category": "PROGRAMMING", "value": 71878},
    {"id": 999, "name": "ELEMENT_0999", "category": "GENERAL", "value": 68521},
    {"id": 1000, "name": "ELEMENT_1000", "category": "PYTHON", "value": 13804},
]

# ============================================================
#                    TERMINAL FUNCTIONS
# ============================================================

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
PURPLE = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RESET = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def wait():
    input("\nAppuie sur ENTREE pour continuer...")

def title():
    print(CYAN + r"""
 __  __ _____ ____   _  _
|  \/  | ____/ ___| | || |
| |\/| |  _| \___ \ | || |_
| |  | | |___ ___) ||__   _|
|_|  |_|_____|____/    |_|

       M E G A   T E R M I N A L
              VERSION 10.0
""" + RESET)

def loading(message):
    print(YELLOW + message + RESET)
    for i in range(30):
        bar = "█" * (i + 1)
        empty = "░" * (29 - i)
        print(f"\r[{bar}{empty}] {(i+1)*100//30}%", end="")
        time.sleep(0.025)
    print()

def show_database():
    clear()
    title()
    print(CYAN + "DATABASE EXPLORER" + RESET)

    for entry in DATABASE[:50]:
        print(
            GREEN + str(entry["id"]) + RESET,
            entry["name"],
            entry["category"],
            entry["value"]
        )

    print("\n1000 éléments disponibles.")
    wait()

def search_database():
    clear()
    title()

    query = input("Recherche : ").upper()
    results = []

    for entry in DATABASE:
        if query in entry["name"] or query in entry["category"]:
            results.append(entry)

    print(GREEN + f"\n{len(results)} résultat(s)." + RESET)

    for entry in results[:100]:
        print(entry)

    wait()

def statistics():
    clear()
    title()

    total = len(DATABASE)
    values = [entry["value"] for entry in DATABASE]

    print("TOTAL :", total)
    print("MINIMUM :", min(values))
    print("MAXIMUM :", max(values))
    print("MOYENNE :", sum(values) / len(values))

    wait()

def calculator():
    clear()
    title()

    print("CALCULATRICE SCIENTIFIQUE")
    print("Opérations : + - * / ** sqrt sin cos tan log")

    try:
        a = float(input("Premier nombre : "))
        op = input("Opération : ")
        
        if op in ["sqrt", "sin", "cos", "tan", "log"]:
            if op == "sqrt":
                result = math.sqrt(a)
            elif op == "sin":
                result = math.sin(math.radians(a))
            elif op == "cos":
                result = math.cos(math.radians(a))
            elif op == "tan":
                result = math.tan(math.radians(a))
            else:
                result = math.log10(a)
        else:
            b = float(input("Deuxième nombre : "))

            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                result = a / b
            elif op == "**":
                result = a ** b
            else:
                print("Opération inconnue.")
                wait()
                return

        print(GREEN + "RESULTAT :", result, RESET)

    except (ValueError, ZeroDivisionError, OverflowError) as error:
        print(RED + "Erreur :", error, RESET)

    wait()

def password_generator():
    clear()
    title()

    try:
        length = int(input("Longueur : "))

        if not 1 <= length <= 500:
            print("Longueur invalide.")
            wait()
            return

        alphabet = string.ascii_letters + string.digits + "!@#$%&*"
        password = "".join(
            random.SystemRandom().choice(alphabet)
            for _ in range(length)
        )

        print(GREEN + "\nMot de passe :", password, RESET)

    except ValueError:
        print("Nombre invalide.")

    wait()

def number_game():
    clear()
    title()

    secret = random.randint(1, 1000)
    attempts = 0

    print("DEVINE LE NOMBRE ENTRE 1 ET 1000")

    while True:
        try:
            number = int(input("> "))
            attempts += 1

            if number < secret:
                print("PLUS GRAND !")
            elif number > secret:
                print("PLUS PETIT !")
            else:
                print(GREEN + "GAGNE !" + RESET)
                print("Essais :", attempts)
                break

        except ValueError:
            print("Entre un nombre.")

    wait()

def random_generator():
    clear()
    title()

    try:
        minimum = int(input("Minimum : "))
        maximum = int(input("Maximum : "))
        count = int(input("Quantité : "))

        if minimum > maximum or not 1 <= count <= 10000:
            print("Paramètres invalides.")
        else:
            for i in range(count):
                print(i + 1, ":", random.randint(minimum, maximum))

    except ValueError:
        print("Erreur de saisie.")

    wait()

def notes():
    clear()
    title()

    filename = "mega_notes.json"

    try:
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)
        else:
            data = []

        print("1. Ajouter une note")
        print("2. Lire les notes")
        choice = input("> ")

        if choice == "1":
            note = input("Nouvelle note : ")
            data.append({
                "date": str(datetime.now()),
                "content": note
            })

            with open(filename, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

            print(GREEN + "Note sauvegardée !" + RESET)

        elif choice == "2":
            for item in data:
                print(item["date"], "-", item["content"])

    except (OSError, json.JSONDecodeError) as error:
        print("Erreur :", error)

    wait()

def matrix():
    clear()
    title()

    chars = "0123456789ABCDEF"

    try:
        for _ in range(100):
            print(GREEN + "".join(
                random.choice(chars) for _ in range(80)
            ) + RESET)
            time.sleep(0.04)

    except KeyboardInterrupt:
        print("Animation arrêtée.")

    wait()

def clock():
    clear()
    title()

    print("HORLOGE")
    print("Date :", datetime.now().strftime("%d/%m/%Y"))
    print("Heure :", datetime.now().strftime("%H:%M:%S"))

    wait()

def menu():
    while True:
        clear()
        title()

        print(PURPLE + "=" * 55 + RESET)
        print(GREEN + """
        [1] Explorer la base de données
        [2] Rechercher un élément
        [3] Statistiques
        [4] Calculatrice scientifique
        [5] Générateur de mots de passe
        [6] Jeu du nombre mystère
        [7] Générateur aléatoire
        [8] Gestionnaire de notes
        [9] Animation Matrix
        [10] Horloge
        [0] Quitter
        """ + RESET)

        choice = input(CYAN + "MEGA >> " + RESET)

        actions = {
            "1": show_database,
            "2": search_database,
            "3": statistics,
            "4": calculator,
            "5": password_generator,
            "6": number_game,
            "7": random_generator,
            "8": notes,
            "9": matrix,
            "10": clock
        }

        if choice == "0":
            print("Fermeture...")
            break

        action = actions.get(choice)

        if action:
            action()
        else:
            print(RED + "Commande inconnue !" + RESET)
            time.sleep(1)

if __name__ == "__main__":
    try:
        loading("INITIALISATION DU SYSTEME...")
        menu()
    except KeyboardInterrupt:
        print("\nArrêt du programme.")

# ============================================================
#                   END OF MEGA TERMINAL
# ============================================================
# SYSTEM MODULE 001 INITIALIZED
# SYSTEM MODULE 002 INITIALIZED
# SYSTEM MODULE 003 INITIALIZED
# SYSTEM MODULE 004 INITIALIZED
# SYSTEM MODULE 005 INITIALIZED
# SYSTEM MODULE 006 INITIALIZED
# SYSTEM MODULE 007 INITIALIZED
# SYSTEM MODULE 008 INITIALIZED
# SYSTEM MODULE 009 INITIALIZED
# SYSTEM MODULE 010 INITIALIZED
# SYSTEM MODULE 011 INITIALIZED
# SYSTEM MODULE 012 INITIALIZED
# SYSTEM MODULE 013 INITIALIZED
# SYSTEM MODULE 014 INITIALIZED
# SYSTEM MODULE 015 INITIALIZED
# SYSTEM MODULE 016 INITIALIZED
# SYSTEM MODULE 017 INITIALIZED
# SYSTEM MODULE 018 INITIALIZED
# SYSTEM MODULE 019 INITIALIZED
# SYSTEM MODULE 020 INITIALIZED
# SYSTEM MODULE 021 INITIALIZED
# SYSTEM MODULE 022 INITIALIZED
# SYSTEM MODULE 023 INITIALIZED
# SYSTEM MODULE 024 INITIALIZED
# SYSTEM MODULE 025 INITIALIZED
# SYSTEM MODULE 026 INITIALIZED
# SYSTEM MODULE 027 INITIALIZED
# SYSTEM MODULE 028 INITIALIZED
# SYSTEM MODULE 029 INITIALIZED
# SYSTEM MODULE 030 INITIALIZED
# SYSTEM MODULE 031 INITIALIZED
# SYSTEM MODULE 032 INITIALIZED
# SYSTEM MODULE 033 INITIALIZED
# SYSTEM MODULE 034 INITIALIZED
# SYSTEM MODULE 035 INITIALIZED
# SYSTEM MODULE 036 INITIALIZED
# SYSTEM MODULE 037 INITIALIZED
# SYSTEM MODULE 038 INITIALIZED
# SYSTEM MODULE 039 INITIALIZED
# SYSTEM MODULE 040 INITIALIZED
# SYSTEM MODULE 041 INITIALIZED
# SYSTEM MODULE 042 INITIALIZED
# SYSTEM MODULE 043 INITIALIZED
# SYSTEM MODULE 044 INITIALIZED
# SYSTEM MODULE 045 INITIALIZED
# SYSTEM MODULE 046 INITIALIZED
# SYSTEM MODULE 047 INITIALIZED
# SYSTEM MODULE 048 INITIALIZED
# SYSTEM MODULE 049 INITIALIZED
# SYSTEM MODULE 050 INITIALIZED